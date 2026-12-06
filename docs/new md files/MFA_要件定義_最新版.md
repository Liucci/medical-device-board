# Devix 二段階認証（メールOTP）要件定義

## 1. 目的

DevixのログインにメールOTP認証を追加し、ID・パスワードに加えて、登録済みメールアドレスの所有確認を必須とする。

認証アプリや電話番号を必要とせず、既存のメール送信基盤（Resend）を利用して実装する。

## 2. 基本方針

-   認証方式：パスワード認証 ＋ メールOTP認証
-   OTP送信先：ユーザーに登録されているメールアドレス
-   メール送信：Resend API
-   OTP認証処理：FastAPI Backend
-   OTP認証対象：全ユーザー
-   OTP認証の省略：不可
-   OTP認証完了前のDashboard表示：不可
-   OTP認証完了前のSupabase Authログイン：不可
-   OTP認証完了後にSupabase Authでパスワードを検証する
-   Supabase
    Auth標準MFAのTOTP・SMSは使用せず、Backendで独自にメールOTP認証を実装する
-   FrontendにはSupabaseのaccess_token・refresh_tokenを渡さない
-   MFA待機中の情報はBackendのメモリ上のSessionに一時保存する
-   MFA専用のCookie名・Session IDは設けず、既存の `session_id`
    に統一する

この方式はSupabase Auth標準のMFAではないため、Supabase
JWTのAALはAAL2にはならない。Devix独自のログイン前段階として二段階認証を実現する。

## 3. Session管理方針

### 3-1. 基本構成

既存のBackend
Session管理機構・共通メモリ領域を利用する。MFA専用のSession保存機構や
`mfa_session_id` は新設しない。

共通のSession保存領域には、認証段階に応じて次のいずれかを保存する。

  ----------------------------------------------------------------------------------------------------------
  認証段階       保存するデータ型      内容
  -------------- --------------------- ---------------------------------------------------------------------
  MFA認証待ち    `PendingMfaSession`   user_id、email、passwordなど

  認証完了       `BackendSession`      user_id、hospital_id、role、access_token、refresh_token、clientなど
  ----------------------------------------------------------------------------------------------------------

-   Cookie名は認証前後とも `session_id` とする。
-   Session
    IDはブラウザセッション単位で発行し、ユーザー全体で1つに固定しない。同じユーザーが別ブラウザ・別端末でログインした場合は、それぞれ別のSessionを持つ。
-   Session IDは十分なランダム性を持つ推測困難な値とする。
-   Session
    IDをキーとしてSessionを取得し、異なるユーザーのSessionが混在・参照されないようにする。
-   MFA待機中の `PendingMfaSession`
    は通常の認証済みSessionとして扱わない。
-   `get_current_session` など通常API用の認証処理は、`BackendSession`
    のみを受け付ける。`PendingMfaSession`
    では通常の認証済みAPIを利用できないようにする。

### 3-2. Session IDの発行・更新

  タイミング          Cookie                           Backend保存内容
  ------------------- -------------------------------- ---------------------
  Login開始前         なし（または既存Cookieを削除）   なし
  MFA開始             `session_id` を新規発行          `PendingMfaSession`
  OTP再送信・検証     同じ `session_id`                `PendingMfaSession`
  Supabase Auth成功   新しい `session_id` に変更       `BackendSession`
  ログイン中          新しい `session_id` を継続使用   `BackendSession`
  Logout              Cookie削除                       Session削除

-   Login開始時に既存の `session_id`
    があれば、既存Sessionを削除しCookieをクリアしてから新しいMFA待機Sessionを発行する。
-   MFA開始からSupabase Auth成功までは、同じ `session_id` を使用する。
-   Supabase Authを含む認証処理がすべて成功した時点でSession
    IDを再発行する。これはログイン前のSession
    IDをログイン後の権限に引き継がないためのセッション固定化対策である。
-   Session ID再発行時は、旧 `PendingMfaSession` を削除し、新しいIDで
    `BackendSession` を保存する。Cookie名は変更せず、値のみ変更する。
-   ログイン成功後は、ログアウトまたはSession失効まで同じ `session_id`
    を使用する。
-   Logoutでは既存のSession削除処理を利用し、SessionとCookieを削除する。

### 3-3. PendingMfaSessionで保持する情報

-   `user_id`
-   `email`
-   `password`
-   必要に応じて認証フロー開始時刻などの内部管理情報

PasswordはOTP認証後にSupabase
Authを実行するために必要な一時情報として、Backendのメモリ上だけに保持する。

-   PasswordをDB、FrontendのReact
    State、LocalStorage、SessionStorageへ保存しない。
-   Passwordをログ・エラーログへ出力しない。
-   OTP認証成功後にSupabase
    Authを実行したら、成功・失敗にかかわらずPendingMfaSessionを破棄する。
-   OTP不一致、期限切れ、送信失敗、Modalによる中止、Session期限切れなど、ログインフローが終了した場合もPendingMfaSessionを破棄する。
-   PendingMfaSessionには短い有効期限を設け、期限切れのSessionを利用できないようにする。具体的なSession有効期限は実装時に設定する。

## 4. ログインフロー

### 4-1. Login画面での入力

1.  ユーザーがLogin画面でメールアドレスとパスワードを入力する。
2.  Loginボタンを押す。
3.  Frontendはメールアドレス・パスワードをBackendのLogin APIへ送信する。
4.  Backendは既存の `session_id` があれば既存Sessionを削除する。
5.  Backendはユーザー情報、ユーザーの有効状態、ログイン禁止状態などを確認する。
6.  OTP発行・メール送信処理を開始し、MFA待機用の `PendingMfaSession`
    を作成する。
7.  Backendは新しい `session_id` をHttpOnly Cookieに設定する。
8.  FrontendはOTP入力Modalを表示する。

PasswordはFrontendからLogin APIへ送信するが、Login
APIの応答後はFrontendに保持し続けず、BackendのPendingMfaSessionで管理する。

登録済み・未登録のメールアドレスによって、Frontendから登録有無を判別できないようにする。

### 4-2. OTP発行・メール送信

Backendでは以下の処理を行う。

1.  Service Role Keyを使用して `public.users`
    からメールアドレスを完全一致で検索する。
2.  ログイン禁止状態でないことを確認する。
3.  対象ユーザーの既存の未使用challengeを使用済みにする。
4.  6桁のOTPを生成する。
5.  OTPをサーバー側秘密鍵でハッシュ化してDBに保存する。
6.  `otp_challenges` にchallengeを作成する。
7.  Resend APIを使用して登録メールアドレスへOTPを送信する。
8.  メール送信に失敗した場合は、該当challengeを使用済み（`used=true`）にして無効化し、ログインフローを終了する。PendingMfaSessionも破棄し、Cookieを削除する。

未登録メールアドレスの場合はOTPを発行・送信しない。ただし、登録有無にかかわらずFrontendには同じ認証開始結果・画面遷移となるようにし、登録有無を判別できない応答にする。

### 4-3. OTP入力Modal

-   OTP入力ModalはLogin画面上に表示する。別ページへの遷移は行わない。
-   OTP入力Modalの表示中はLogin画面を操作できないようにする。
-   ユーザーはメールに記載されたOTPを入力する。
-   FrontendはOTP検証APIへOTPのみを送信する。email、password、user_id、challenge_idは送信しない。
-   BackendはCookieの `session_id`
    からPendingMfaSessionを取得し、user_idを特定する。
-   OTPの再送信機能を設ける。再送信APIもCookieの `session_id`
    からユーザーを特定し、リクエストBodyにemailやuser_idを含めない。
-   Modalを閉じた場合はログイン処理を中止し、Backendへ中止要求を送信する。BackendはPendingMfaSessionと対象ユーザーの未使用challengeを無効化し、Cookieを削除する。
-   Modalを閉じた場合は最初のLogin画面からやり直す。

### 4-4. OTP検証とSupabase Auth認証

FrontendからBackendへ送信する情報：

  項目   用途
  ------ -----------
  otp    OTP検証用

Backendでは以下の順序で処理する。

1.  Cookieの `session_id` からPendingMfaSessionを取得する。
2.  Sessionが存在し、有効期限内であり、MFA待機状態であることを確認する。
3.  PendingMfaSessionのuser_idを使用して、対象ユーザーのログイン禁止状態を確認する。
4.  `otp_challenges` から対象user_idの最新の未使用challengeを取得する。
5.  challengeが存在し、有効期限内であることを確認する。
6.  OTPを照合する。検証とchallengeの使用済み更新は原子的に処理する。
7.  OTPが正しい場合のみ、Supabase Authの `sign_in_with_password()`
    を実行する。email・passwordはPendingMfaSessionから取得する。
8.  Supabase Authの `user.id`
    とPendingMfaSessionのuser_idが一致することを確認する。
9.  既存のログイン処理に従ってユーザー情報を取得する。
10. ユーザーの有効状態、所属病院の有効状態、権限などを確認する。
11. すべて成功した場合に限り、認証済みBackendSessionを作成する。

OTP認証に成功しただけではログインを完了させない。OTP認証後のパスワード認証に失敗した場合もchallengeは使用済みのままとし、PendingMfaSessionを破棄する。ユーザーは最初のLogin画面からやり直す。

### 4-5. Backend Session確立

すべての認証・利用条件確認が成功した場合に限り、通常のBackendSessionを生成する。

1.  新しいSession IDを発行する。
2.  認証済み情報を持つBackendSessionを新しいSession IDで保存する。
3.  MFA開始時のPendingMfaSessionと旧Session IDを削除する。
4.  Cookie名 `session_id` の値を新しいSession IDに更新する。
5.  Frontendへログイン成功を返し、Dashboardへ遷移する。

-   Supabaseのaccess_token・refresh_tokenはBackendSessionで管理する。
-   FrontendにはSupabaseのトークンを渡さない。
-   ログイン成功後のSession管理は既存実装を利用する。

## 5. OTPチャレンジ・同時実行の管理

### 5-1. challengeの特定

-   Frontendにchallenge_idを保持・送信させない。
-   BackendはPendingMfaSessionのuser_idを利用してchallengeを特定する。
-   同一ユーザーについて有効な未使用challengeは常に1件とする。
-   OTP検証時は `user_id`、`used=false`、`created_at`
    の新しい順で最新challengeを特定し、`expires_at` も確認する。
-   challengeの主キー `id` はDB内部の識別子として保持するが、Frontend
    APIには公開しない。
-   新しいOTPを発行するときは、同一ユーザーの既存未使用challengeをすべて使用済みにしてから新しいchallengeを作成する。

### 5-2. 同時ログイン・同時検証

-   同一ユーザーから複数のログイン開始要求があった場合、新しいOTP発行処理が古い未使用challengeを無効化する。
-   同じchallengeに対して複数のOTP検証要求が同時に発生した場合、原子的な使用済み更新により最初に処理を完了した1件だけを有効とする。
-   先に使用済みになったchallengeに対する後続要求は拒否する。
-   すでに使用済みのchallengeを参照したことによる競合エラーは、OTP入力間違いとして
    `otp_try_count` に加算しない。
-   同時実行数に応じた個別処理は設けず、challengeの原子的な消費によって一律に制御する。
-   DB処理ではトランザクションや行ロック等を利用し、challengeの二重使用・再送信回数の競合を防止する。

## 6. セキュリティ要件

### 6-1. Supabase Authのセッション発行制御

OTP認証が完了する前にSupabase
Authのパスワード認証を実行してはならない。これにより、OTP認証前にSupabaseのAAL1セッションが発行されることを防ぐ。

### 6-2. OTPの安全な管理

-   OTPは平文でDBに保存しない。
-   サーバー側の秘密鍵を利用してHMAC等でハッシュ化する。
-   OTPはユーザー単位で管理し、同一ユーザーの有効challengeを1件に限定する。
-   OTPの検証を試みたchallengeは、正誤にかかわらず使用済みにする。
-   再送信時は以前のchallengeを使用済みにして無効化する。
-   メール送信に失敗したchallengeも使用済みにして無効化する。
-   OTPの検証と使用済み更新は原子的に処理し、二重使用を防止する。

### 6-3. アカウント列挙対策

登録済み・未登録のメールアドレスで、外部から観測できる挙動を可能な限り統一する。

-   APIレスポンスを統一する。
-   OTP入力Modalの表示を統一する。
-   登録有無を示すエラーメッセージを表示しない。
-   処理時間の大きな差が生じないよう配慮する。

### 6-4. OTP送信の不正利用対策

-   メールアドレス単位の送信回数制限
-   IPアドレス単位の送信回数制限
-   OTP再送信の間隔制限
-   不審な送信・認証試行の記録
-   Resendの送信状況・利用量の監視

IPアドレス単位のアクセス制限はCloudflareで管理する。

### 6-5. Session・機密情報の管理

-   `session_id` は推測困難なランダム値とする。
-   CookieはHttpOnlyとし、開発・本番環境に応じてSecure、SameSiteを適切に設定する。
-   PendingMfaSessionは通常の認証済みSessionとして扱わない。
-   通常APIはBackendSessionのみを受け付ける。
-   認証成功時にSession IDを再発行し、ログイン前のSession
    IDをログイン後に引き継がない。
-   Password、OTP、Supabaseトークンなどの機密情報をログに出力しない。
-   HTTPSで通信する。

## 7. Frontend要件

### 7-1. Login画面

-   メールアドレス入力
-   パスワード入力
-   Loginボタン

### 7-2. OTP入力Modal

-   Login画面上にModalとして表示する。
-   OTP入力欄
-   認証ボタン
-   OTP再送信ボタン
-   Modalを閉じる操作
-   認証エラー表示
-   OTP送信エラー表示

### 7-3. Frontendでの一時情報保持

  情報            保持場所                 保持期間
  --------------- ------------------------ ----------------------------------
  email           Login画面のReact State   Login開始まで
  password        Login画面のReact State   Login API送信まで
  OTP             React State              OTP入力・認証処理中
  Modal表示状態   React State              Modal表示中
  session_id      HttpOnly Cookie          Backendが管理するSession有効期間

-   PasswordはLogin API送信後、FrontendのReact
    Stateから速やかに破棄する。
-   PasswordやOTPをLocalStorage、SessionStorageへ保存しない。
-   Frontendはchallenge_id、user_id、email、passwordをOTP検証API・再送信APIへ送信しない。
-   Modalを閉じた場合はOTPなどログイン処理に関するStateを初期化し、Backendへ中止要求を送る。
-   ページをリロードした場合やブラウザを閉じた場合は、Login処理を継続せず最初からやり直す。Backend側でもPendingMfaSessionに有効期限を設け、不要な仮Sessionを失効させる。
-   OTP認証・ログインが完了した場合も、OTPをFrontendのStateから破棄する。

## 8. メール要件

-   既存のResend APIを使用する。
-   Devixの既存メールデザインに合わせる。
-   OTPと有効期限を明記する。
-   OTPの取り扱いに関する注意事項を記載する。
-   再送信時には新しいOTPを発行する。

## 9. DB・Backend設計要件

既存の `users` と `otp_challenges`
の2テーブルを使用する。新規テーブルは作成しない。

### 9-1. usersテーブル

ユーザー単位の認証失敗回数とログイン禁止ペナルティを管理する。

追加カラム：

  --------------------------------------------------------------------------------------
  カラム名         データ型      初期値        説明
  ---------------- ------------- ------------- -----------------------------------------
  otp_try_count    integer       0             OTP認証失敗回数

  otp_lock_until   timestamptz   NULL          ログイン禁止ペナルティの解除日時（UTC）
  --------------------------------------------------------------------------------------

動作要件：

-   OTP認証失敗時に `otp_try_count` を1加算する。
-   OTP認証失敗が3回に達した場合、60分間のログイン禁止とする。
-   OTP再送信上限に達した場合も、同じ60分間のログイン禁止とする。
-   ペナルティ中は初回OTP発行を含めログイン不可とする。
-   ペナルティ発生時は、対象ユーザーの未使用challengeを無効化する。
-   ペナルティ解除後は新しいログインフローを開始できる。
-   ログイン成功時に `otp_try_count = 0`、`otp_lock_until = NULL`
    にリセットする。
-   OTP入力誤りと、同時検証で既に消費済みとなったchallengeへの競合要求は区別し、後者は失敗回数に加算しない。

### 9-2. otp_challengesテーブル

OTP認証情報と認証フロー単位の再送信回数を管理する。

  カラム名       データ型      初期値              説明
  -------------- ------------- ------------------- -----------------------------
  id             uuid          gen_random_uuid()   主キー・内部challenge識別子
  user_id        uuid          \-                  対象ユーザーID
  otp_hash       text          \-                  OTPのハッシュ値
  used           boolean       false               使用済み判定
  expires_at     timestamptz   \-                  OTP有効期限（UTC）
  created_at     timestamptz   now()               レコード作成日時（UTC）
  resend_count   integer       0                   OTP再送信回数

合計7カラム。

再送信時は新しいchallengeを作成し、古いchallengeを使用済みにする。

  操作            challenge     resend_count
  --------------- ----------- --------------
  初回発行        A                        0
  1回目の再送信   B                        1
  2回目の再送信   C                        2
  3回目の再送信   D                        3

-   同一ユーザーの有効なchallengeが存在する場合は再送信扱いとする。
-   再送信回数は新しいchallengeに引き継ぐ。
-   `flow_id` は使用しない。
-   Frontendへchallenge_idを公開しない。
-   再送信上限到達時は60分間のログイン禁止ペナルティを設定する。

### 9-3. OTP認証・送信制限

  項目                 決定内容
  -------------------- ----------------------------------------
  OTP桁数              6桁
  OTP有効期限          10分
  再送信方法           ユーザーが再送信ボタンを押した場合のみ
  再送信間隔           2秒
  再送信上限           3回
  最大送信数           初回＋再送信3回＝4通
  再送信上限到達時     60分間ログイン禁止
  OTP入力失敗          1回の検証でchallengeを消費
  OTP認証失敗上限      3回
  認証失敗上限到達時   60分間ログイン禁止
  ペナルティ中         初回OTP発行を含めログイン不可

再送信間隔の判定：

-   `otp_challenges.created_at` を利用する。
-   最後のOTP発行から2秒未満の場合は再送信を拒否する。
-   2秒経過後は再送信可能とする。
-   専用カラムの追加は不要。

### 9-4. 時刻管理

  対象                  仕様
  --------------------- ---------------------
  DB保存                UTC
  DBデータ型            timestamptz
  Backendでの時刻判定   UTC
  Frontendでの表示      JST（UTC+9）
  OTP有効期限           発行時刻から10分
  再送信間隔            前回発行時刻から2秒
  ペナルティ            発生時刻から60分

時刻の保存・判定はUTCに統一し、画面表示時のみ必要に応じてJSTに変換する。

### 9-5. DB処理・制限管理の責務

1.  OTPの平文はDBに保存せず、サーバー側の秘密鍵を使用してハッシュ化する。
2.  OTP検証とchallengeの使用済み更新は原子的に実行する。
3.  再送信時の旧challenge無効化と新challenge作成はトランザクションで実行する。
4.  同一ユーザーの同時リクエストによる回数制限の超過を防止する。
5.  同一ユーザーに有効なchallengeが複数存在しないようにする。
6.  ペナルティ発生時は未使用challengeを無効化する。
7.  ペナルティ判定はBackend側で実施する。
8.  OTP認証成功後にSupabase Authのパスワード認証を実行する。
9.  認証成功後にSession IDを再発行してBackendSessionを確立する。
10. Password・OTPなどの認証情報をログに出力しない。

  制御対象                       管理場所
  ------------------------------ ------------------------------------
  OTP認証失敗回数                `users.otp_try_count`
  60分間のログイン禁止           `users.otp_lock_until`
  OTP再送信回数                  `otp_challenges.resend_count`
  OTPハッシュ                    `otp_challenges.otp_hash`
  OTP有効期限                    `otp_challenges.expires_at`
  OTP使用済み判定                `otp_challenges.used`
  IPアドレス単位のアクセス制限   Cloudflare
  MFA待機中のemail・password     Backendメモリ上のPendingMfaSession
  認証済みSession情報            Backendメモリ上のBackendSession

### 9-6. DB変更まとめ

  テーブル         変更内容
  ---------------- -------------
  users            2カラム追加
  otp_challenges   1カラム追加
  新規テーブル     なし

## 10. API構成案

API名は既存Backendの命名規則に合わせて確定する。役割とFrontendから送信する情報は以下のとおり。

  -----------------------------------------------------------------------------------------------------------------------------------------------
  API                   リクエスト情報    Cookie                                        目的
  --------------------- ----------------- --------------------------------------------- ---------------------------------------------------------
  `POST /login`         email、password   既存Cookieがあれば削除。成功時に仮Session用   PendingMfaSession作成、OTP発行・送信
                                          `session_id` を設定                           

  `POST /mfa/resend`    Bodyなし          `session_id`                                  PendingMfaSessionからユーザーを特定しOTP再送信

  `POST /mfa/verify`    otp               `session_id`                                  OTP検証、Supabase Auth、BackendSession確立

  `POST /mfa/cancel`    Bodyなし          `session_id`                                  MFA中止、PendingMfaSession・challenge無効化、Cookie削除

  `POST /logout`        Bodyなし          `session_id`                                  認証済みBackendSession削除、Cookie削除

  `GET /current-user`   なし              `session_id`                                  認証済みBackendSessionからユーザー情報取得
  -----------------------------------------------------------------------------------------------------------------------------------------------

-   OTP検証・再送信・中止APIでは、Frontendからemail、password、user_id、challenge_idを受け取らない。
-   BackendはCookieの `session_id`
    からPendingMfaSessionを取得し、対象ユーザーを特定する。
-   `/mfa/verify` の成功時に同じCookie名 `session_id`
    の値を新しいSession IDへ変更する。
-   `/current-user` は認証済みBackendSessionのみを受け付ける。
-   APIレスポンスにはSupabaseトークン、Password、OTPハッシュなどの機密情報を含めない。

## 11. エラー処理

  ------------------------------------------------------------------------------------------------------------------------------------
  状況                                      処理
  ----------------------------------------- ------------------------------------------------------------------------------------------
  未登録メールアドレス                      OTPを発行せず、登録有無を判別できない同一応答とする

  OTP送信失敗                               challengeを無効化し、PendingMfaSessionとCookieを削除。最初からやり直す

  OTP未到着・入力前                         OTP検証不可。challengeが存在しない場合は拒否

  OTP不一致                                 challengeを使用済みにし、認証失敗回数を加算。PendingMfaSessionを破棄して最初からやり直す

  OTP期限切れ                               認証失敗。challengeを再利用せず、最初からやり直す

  OTP検証済みchallengeの再利用              認証拒否。OTP失敗回数には加算しない

  同時検証による使用済み競合                後続要求を拒否。OTP失敗回数には加算しない

  再送信間隔未経過                          再送信を拒否。challenge・Sessionは維持

  再送信上限到達                            60分間ログイン禁止。未使用challengeとPendingMfaSessionを無効化

  OTP認証失敗上限到達                       60分間ログイン禁止。未使用challengeとPendingMfaSessionを無効化

  Modalを閉じる                             PendingMfaSessionと未使用challengeを無効化し、Cookieを削除

  ページリロード・ブラウザ終了              Frontendからログイン処理を継続しない。PendingMfaSessionは期限切れ等で失効させる

  OTP認証成功・パスワード不一致             ログイン拒否。challengeとPendingMfaSessionを破棄

  user_id不一致                             ログイン拒否。Sessionと認証情報を破棄

  ユーザー無効                              ログイン拒否。Sessionと認証情報を破棄

  病院無効                                  ログイン拒否。Sessionと認証情報を破棄

  Supabase Auth障害                         ログイン拒否。PendingMfaSessionと認証情報を破棄

  PendingMfaSessionが存在しない・期限切れ   MFA処理を拒否し、Cookieを削除。最初からやり直す

  認証済みSession IDでMFA APIを呼び出す     状態不一致として拒否
  ------------------------------------------------------------------------------------------------------------------------------------

## 12. 実装時の注意点・今後の検討事項

-   OTP認証完了前にBackendSessionを確立しない。
-   OTP認証完了前にSupabase Authのパスワード認証を実行しない。
-   OTP認証成功後のパスワード認証で失敗した場合、OTP認証状態を再利用できないようにする。
-   OTP送信処理の非同期実行中に再送信された場合、古い処理が新しいOTPを上書き・復活させないようにする。
-   複数のログイン要求が同時に発生した場合も、DBトランザクション等でchallengeの整合性を保つ。
-   PendingMfaSessionの有効期限・期限切れSessionの掃除方法を実装時に決定する。
-   古いOTP challengeレコードの削除方法は、MFA実装完了後に検討する。
-   OTP送信失敗時はchallengeを無効化し、PendingMfaSessionも破棄する。
-   Password・OTPなどの機密情報をAPIログやエラーログに出力しない。
-   HTTPSで通信する。
-   既存のBackend
    Session、認証チェック、ログイン後の初期化処理との整合性を保つ。
-   現在のUvicorn単一ワーカープロセス構成ではメモリ上のSession管理を利用する。将来複数ワーカー・複数インスタンスへ拡張する場合は、共有Sessionストレージを検討する。プロセス再起動・デプロイ時にはメモリ上のSessionが失われるため、再ログインが必要となる。

## 13. 認証フローの最終形

**Login画面でメールアドレス・パスワード入力 → Loginクリック →
Backendが既存Sessionを削除 → PendingMfaSession作成・OTP発行とメール送信
→ 仮Session用 `session_id` Cookie設定 → OTP入力Modal表示 →
OTPのみをBackendへ送信 → Cookieのsession_idからPendingMfaSession取得 →
OTP検証 → Supabase Authパスワード認証 → ユーザー・病院状態確認 →
PendingMfaSession削除 → 新しいSession IDを発行してBackendSession確立 →
`session_id` Cookie更新 → Dashboard**

Modalを閉じた場合、ページをリロードした場合、ブラウザを閉じた場合はログイン処理を中止し、最初のLogin画面からやり直す。Backend側でもPendingMfaSessionの有効期限を管理する。

OTP認証とパスワード認証の両方が成功した場合にのみログインを完了する。

ログイン成功後は、再発行された `session_id`
をLogoutまで継続して使用する。
