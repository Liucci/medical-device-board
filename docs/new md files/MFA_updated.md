# Devix 二段階認証（メールOTP）要件定義

## 1. 目的

DevixのログインにメールOTP認証を追加し、ID・パスワードに加えて、登録済みメールアドレスの所有確認を必須とする。

認証アプリや電話番号を必要とせず、既存のメール送信基盤（Resend）を利用して実装する。

## 2. 基本方針

- 認証方式：パスワード認証 ＋ メールOTP認証
- OTP送信先：ユーザーに登録されているメールアドレス
- メール送信：Resend API
- OTP認証処理：FastAPI Backend
- OTP認証対象：全ユーザー
- OTP認証の省略：不可
- OTP認証完了前のDashboard表示：不可
- OTP認証完了前のSupabase Authログイン：不可
- OTP認証完了後にSupabase Authでパスワードを検証する
- Supabase Auth標準MFAのTOTP・SMSは使用せず、Backendで独自にメールOTP認証を実装する

この方式はSupabase Auth標準のMFAではないため、Supabase JWTのAALはAAL2にはならない。Devix独自のログイン前段階として二段階認証を実現する。

## 3. ログインフロー

### 3-1. Login画面での入力

1. ユーザーがLogin画面でメールアドレスとパスワードを入力する。
2. Loginボタンを押す。
3. Frontendはメールアドレスを送信してOTP発行APIを呼び出す。
4. APIの応答を待たずに、Login画面上へOTP入力Modalを表示する。
5. OTP入力Modalの表示中も、メールアドレス・パスワード・challenge_idをFrontendのReact Stateで一時保持する。

パスワードはOTP認証後のSupabase Auth認証に使用するため、Modalを閉じるか認証が完了するまでReact Stateに保持する。

### 3-2. OTP発行・メール送信

FrontendからBackendへ送信する情報：
- email

Backendでは以下の処理を行う。

1. Service Role Keyを使用して `public.users` からメールアドレスを完全一致で検索する。
2. 登録済みユーザーであればOTPを生成する。
3. OTPをハッシュ化してDBに保存する。
4. challenge_idを発行し、OTPを個別の認証チャレンジに紐付ける。
5. Resend APIを使用して登録メールアドレスへOTPを送信する。
6. メール送信に失敗した場合は、該当challengeを使用済み（`used=true`）にして無効化する。

未登録メールアドレスの場合はOTPを発行・送信しない。ただし、登録有無にかかわらずFrontendには同じOTP入力Modalを表示し、APIの応答内容や画面表示から登録有無を判別できないようにする。

### 3-3. OTP入力Modal

- OTP入力ModalはLogin画面上に表示する。別ページへの遷移は行わない。
- OTPメールの送信完了前でも入力・認証操作を可能とする。
- ユーザーはメールに記載されたOTPを入力する。
- FrontendはOTP認証・ログインAPIへ、email、password、challenge_id、OTPを送信する。
- OTPがまだ発行・保存されていない場合や、メール送信処理に失敗している場合は認証失敗とする。
- OTPの再送信機能を設ける。
- Modalを閉じた場合はログイン処理を中止し、最初のLogin画面からやり直す。

### 3-4. OTP検証とSupabase Auth認証

FrontendからBackendへ送信する情報：

| 項目 | 用途 |
|---|---|
| email | Supabase Auth認証用 |
| password | Supabase Auth認証用 |
| challenge_id | OTPチャレンジの特定 |
| otp | OTP検証用 |

Backendでは以下の順序で処理する。

1. challenge_idからOTPチャレンジを取得する。
2. challengeが存在し、未使用で、有効期限内であることを確認する。
3. OTPを照合する。
4. OTPが正しい場合も誤っている場合も、challengeを使用済みにして再利用できないようにする。
5. OTP検証に成功した場合のみ、Supabase Authの `signInWithPassword()` を実行する。
6. Supabase Authの `user.id` とOTPチャレンジの `user_id` が一致することを確認する。
7. 既存のログイン処理に従ってユーザー情報を確認する。
8. ユーザーの有効状態、所属病院の有効状態、権限などを確認する。

OTP認証に成功しただけではログインを完了させない。OTP認証後のパスワード認証に失敗した場合もchallengeは使用済みのままとし、OTPを再利用できないようにする。ユーザーは最初のLogin画面からやり直す。

### 3-5. Backend Session確立

すべての認証・利用条件確認が成功した場合に限り、Backend Sessionを生成する。

- session_idを発行する。
- HttpOnly Cookieとしてsession_idを設定する。
- Supabaseのaccess_token・refresh_tokenはBackend Sessionで管理する。
- FrontendにはSupabaseのトークンを渡さない。
- 正常に完了した場合のみDashboardへ遷移する。

## 4. セキュリティ要件

### 4-1. Supabase Authのセッション発行制御

OTP認証が完了する前にSupabase Authのパスワード認証を実行してはならない。これにより、OTP認証前にSupabaseのAAL1セッションが発行されることを防ぐ。

### 4-2. OTPの安全な管理

- OTPは平文でDBに保存しない。
- サーバー側の秘密鍵を利用してハッシュ化する。
- OTPはユーザー単位だけでなくchallenge_id単位で管理する。
- OTPの検証を試みたchallengeは、成功・失敗にかかわらず使用済みにする。
- 再送信時は以前のchallengeを使用済みにして無効化する。
- メール送信に失敗したchallengeも使用済みにして無効化する。
- OTPの検証と使用済み更新は原子的に処理し、二重使用を防止する。

### 4-3. アカウント列挙対策

登録済み・未登録のメールアドレスで、外部から観測できる挙動を可能な限り統一する。

- APIレスポンスを統一する。
- OTP入力Modalの表示を統一する。
- 登録有無を示すエラーメッセージを表示しない。
- 未登録の場合も同じ認証フローを表示する。
- 処理時間の大きな差が生じないよう配慮する。

### 4-4. OTP送信の不正利用対策

- メールアドレス単位の送信回数制限
- IPアドレス単位の送信回数制限
- OTP再送信の間隔制限
- 不審な送信・認証試行の記録
- Resendの送信状況・利用量の監視

OTPは1回の検証でchallengeを消費するため、同じchallengeに対する複数回の入力試行は認めない。

### 4-5. 認証チャレンジの管理

- challenge_idを使用して認証処理を個別管理する。
- OTPの有効期限を管理する。
- 使用済み・期限切れのチャレンジを再利用できないようにする。
- 再送信時は新しいchallengeを作成し、古いchallengeを使用済みにする。
- Modalを閉じてログインを中止した場合、FrontendからBackendへ中止要求を送り、該当challengeを使用済みにする。
- 不要になったチャレンジ情報は一定期間後に削除する。

## 5. Frontend要件

### 5-1. Login画面

- メールアドレス入力
- パスワード入力
- Loginボタン

### 5-2. OTP入力Modal

- Login画面上にModalとして表示する。
- OTP入力欄
- 認証ボタン
- OTP再送信ボタン
- Modalを閉じる操作
- 認証エラー表示
- OTP送信エラー表示

OTP入力Modalはメール送信完了前に操作可能とする。メール送信が完了していない段階でOTPを検証した場合は、認証失敗として扱う。

### 5-3. Frontendでの一時情報保持

| 情報 | 保持場所 | 保持期間 |
|---|---|---|
| email | React State | ログイン処理中 |
| password | React State | OTP認証・ログイン処理中 |
| challenge_id | React State | OTP認証処理中 |
| OTP | React State | OTP入力・認証処理中 |
| Modal表示状態 | React State | Modal表示中 |

- パスワードやOTPをLocalStorage、SessionStorage、Cookieに保存しない。
- React StateはDevToolsから閲覧可能であることを前提とし、認証処理中のみ一時保持する。
- Modalを閉じた場合は、email、password、challenge_id、OTPなどログイン処理に関するStateを初期化する。
- Modalを閉じた場合は、challenge_idが存在すればBackendへ中止要求を送り、challengeを無効化する。
- ブラウザを閉じた場合やページをリロードした場合はStateが失われるため、最初のLogin画面からやり直す。
- OTP認証・ログインが完了した場合も、passwordとOTPをFrontendのStateから破棄する。

## 6. メール要件

- 既存のResend APIを使用する。
- Devixの既存メールデザインに合わせる。
- OTPと有効期限を明記する。
- OTPの取り扱いに関する注意事項を記載する。
- 再送信時には新しいOTPを発行する。

## 7. DB・Backend設計要件

認証チャレンジを管理するテーブルを設ける。

### 7-1. OTPチャレンジテーブル

| カラム | 型 | 用途 |
|---|---|---|
| id | uuid | challenge_id。デフォルトでUUIDを生成 |
| user_id | uuid | 対象ユーザー |
| otp_hash | text | OTPのハッシュ |
| used | bool | 使用済みフラグ。デフォルトfalse |
| expires_at | timestamptz | OTP有効期限 |
| created_at | timestamptz | 作成日時。デフォルトnow() |

上記6カラムを確定構成とする。attempts、max_attempts、used_at、sent_at、statusなどの追加カラムは設けない。

- OTPの誤入力を含め、検証を行ったchallengeは使用済みにする。
- 再送信時は新しい行を作成し、古いchallengeのusedをtrueにする。
- メール送信失敗時は該当challengeのusedをtrueにする。
- challengeの検証とused更新は原子的に実行する。
- `created_at`はchallenge作成日時として扱う。メール送信時刻との数秒程度の差は許容する。

Service Role KeyはBackendのみで使用し、Frontendへ公開しない。

### 7-2. API構成案

| API | 送信情報 | 目的 |
|---|---|---|
| `POST /mfa/create-challenge` | email | OTP発行・メール送信 |
| `POST /mfa/verify-and-login` | email、password、challenge_id、otp | OTP検証とSupabase Auth認証、Backend Session確立 |
| challenge中止API | challenge_id | Modalを閉じた際のchallenge無効化 |

## 8. エラー処理

| 状況 | 処理 |
|---|---|
| 未登録メールアドレス | OTPを発行せず、同じOTP Modalを表示 |
| OTP送信失敗 | 認証不可。challengeを無効化し、再送信可能にする |
| OTP未到着・入力前 | OTP検証失敗 |
| OTP不一致 | challengeを使用済みにし、最初からやり直す |
| OTP期限切れ | 認証失敗。再送信または最初からやり直す |
| OTP検証済みchallengeの再利用 | 認証拒否 |
| Modalを閉じる | challengeを無効化し、Login画面からやり直す |
| ページリロード・ブラウザ終了 | Frontend Stateが失われるため、Login画面からやり直す |
| OTP認証成功・パスワード不一致 | ログイン拒否。challengeは再利用不可 |
| user_id不一致 | ログイン拒否 |
| ユーザー無効 | ログイン拒否 |
| 病院無効 | ログイン拒否 |
| Supabase Auth障害 | ログイン拒否。安全に認証状態を破棄 |

## 9. 実装時の注意点

- OTP認証完了前にBackend Sessionを確立しない。
- OTP認証完了前にSupabase Authのパスワード認証を実行しない。
- OTP認証成功後のパスワード認証で失敗した場合、OTP認証状態を再利用できないようにする。
- OTP送信処理の非同期実行中に再送信された場合、古い処理が新しいOTPを上書き・復活させないようにする。
- 複数のログイン要求が同時に発生した場合のチャレンジ管理を明確にする。
- パスワード・OTPなどの機密情報をAPIログやエラーログに出力しない。
- HTTPSで通信する。
- 既存のBackend Session、認証チェック、ログイン後の初期化処理との整合性を保つ。




- 既存の users と otp_challenges の2テーブルを使用する。
- 新規テーブルは作成しない。
- ユーザー単位の認証失敗回数・ログイン禁止状態は users で管理する。
- OTP認証情報・再送信回数は otp_challenges で管理する。
- IPアドレス単位のアクセス制限はCloudflareで管理する。
- 時刻データはUTCで保存・処理する。
2. users テーブル
ユーザー単位の認証失敗回数とログイン禁止ペナルティを管理する。
追加カラム
カラム名	データ型	初期値	説明
otp_try_count	integer	0	OTP認証失敗回数
otp_lock_until	timestamptz	NULL	ログイン禁止ペナルティの解除日時（UTC）

動作要件
- OTP認証失敗時に otp_try_count を1加算する。
- OTP認証失敗が3回に達した場合、60分間のログイン禁止とする。
- OTP再送信上限に達した場合も、同じ60分間のログイン禁止とする。
- ペナルティ中は初回OTP発行を含めログイン不可とする。
- ペナルティ発生時は、対象ユーザーの未使用challengeを無効化する。
- ペナルティ解除後は新しいログインフローを開始できる。
- ログイン成功時に otp_try_count = 0、otp_lock_until = NULL にリセットする。
3. otp_challenges テーブル
OTP認証情報と認証フロー単位の再送信回数を管理する。
テーブル構造
カラム名	データ型	初期値	説明
id	uuid	gen_random_uuid()	challenge_id・主キー
user_id	uuid	-	対象ユーザーID
otp_hash	text	-	OTPのハッシュ値
used	boolean	false	使用済み判定
expires_at	timestamptz	-	OTP有効期限（UTC）
created_at	timestamptz	now()	レコード作成日時（UTC）
resend_count	integer	0	OTP再送信回数

合計7カラム
再送信時の動作
再送信時は新しいchallengeを作成し、古いchallengeを使用済みにする。
操作	challenge	resend_count
初回発行	A	0
1回目の再送信	B	1
2回目の再送信	C	2
3回目の再送信	D	3

- 同一ユーザーの有効なchallengeが存在する場合は再送信扱いとする。
- 再送信回数は新しいchallengeに引き継ぐ。
- flow_id は使用しない。
- 再送信上限到達時は60分間のログイン禁止ペナルティを設定する。
4. OTP認証・送信制限
項目	決定内容
OTP桁数	6桁
OTP有効期限	10分
再送信方法	ユーザーが再送信ボタンを押した場合のみ
再送信間隔	2秒
再送信上限	3回
最大送信数	初回＋再送信3回＝4通
再送信上限到達時	60分間ログイン禁止
OTP入力失敗	1回の検証でchallengeを消費
OTP認証失敗上限	3回
認証失敗上限到達時	60分間ログイン禁止
ペナルティ中	初回OTP発行を含めログイン不可

再送信間隔の判定
- otp_challenges.created_at を利用する。
- 最後のOTP発行から2秒未満の場合は再送信を拒否する。
- 2秒経過後は再送信可能とする。
- 専用カラムの追加は不要。
5. 時刻管理
対象	仕様
DB保存	UTC
DBデータ型	timestamptz
Backendでの時刻判定	UTC
Frontendでの表示	JST（UTC+9）
OTP有効期限	発行時刻から10分
再送信間隔	前回発行時刻から2秒
ペナルティ	発生時刻から60分

時刻の保存・判定はUTCに統一し、画面表示時のみ必要に応じてJSTに変換する。
6. DB処理・セキュリティ要件
1. OTPの平文はDBに保存せず、サーバー側の秘密鍵を使用してハッシュ化する。
2. OTP検証とchallengeの使用済み更新は原子的に実行する。
3. 再送信時の旧challenge無効化と新challenge作成はトランザクションで実行する。
4. 同一ユーザーの同時リクエストによる回数制限の超過を防止する。
5. 同一ユーザーに有効なchallengeが複数存在しないようにする。
6. ペナルティ発生時は未使用challengeを無効化する。
7. ペナルティ判定はBackend側で実施する。
8. OTP認証成功後にSupabase Authのパスワード認証を実行する。
9. 認証成功後にBackend Sessionを確立する。
10. パスワード・OTPなどの認証情報をログに出力しない。
7. 制限管理の責務
制御対象	管理場所
OTP認証失敗回数	users.otp_try_count
60分間のログイン禁止	users.otp_lock_until
OTP再送信回数	otp_challenges.resend_count
OTPハッシュ	otp_challenges.otp_hash
OTP有効期限	otp_challenges.expires_at
OTP使用済み判定	otp_challenges.used
IPアドレス単位のアクセス制限	Cloudflare

8. DB変更まとめ
テーブル	変更内容
users	2カラム追加
otp_challenges	1カラム追加
新規テーブル	なし

9. 今後の検討事項
- 古いOTP challengeレコードの削除方法
- OTP送信失敗時のchallengeの扱い
- 同時リクエスト時の排他制御の具体的な実装方法
以上をMFAのDB構造・制限仕様の要件定義とします。
## 認証フローの最終形

**Login画面でメールアドレス・パスワード入力 → Loginクリック → OTP発行API呼び出しと同時にOTP入力Modal表示 → OTP発行・メール送信 → OTP入力 → email・password・challenge_id・OTPをBackendへ送信 → OTP検証 → Supabase Authパスワード認証 → Backend Session確立 → Dashboard**

Modalを閉じた場合、ページをリロードした場合、ブラウザを閉じた場合はログイン処理を中止し、最初のLogin画面からやり直す。

OTP認証とパスワード認証の両方が成功した場合にのみログインを完了する。
