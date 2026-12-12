import os
import requests


def send_mfa_otp_mail(
    email: str,
    otp: str,
):
    print("send_mfa_otp_mail")

    resend_api_key = os.getenv("RESEND_API_KEY")
    if not resend_api_key:
        raise RuntimeError("RESEND_API_KEY is not configured")
    try:
        response = requests.post(
            "https://api.resend.com/emails",
            headers={
                "Authorization": f"Bearer {resend_api_key}",
                "Content-Type": "application/json",
            },
            json={
                "from": "Devix <no-reply@devix.jp>",
                "to": [email],
                "subject": "Devix ログイン認証コード",
                "html": f"""
                    <h2>ログイン認証コード</h2>

                    <p>
                        Devixへのログイン認証コードをお知らせします。
                    </p>

                    <p style="font-size: 28px; font-weight: bold; letter-spacing: 6px;">
                        {otp}
                    </p>

                    <p>
                        認証コードの有効期限は10分間です。
                    </p>

                    <p>
                        ※セキュリティ保護のため、ログイン完了前に認証コードを3回以上再発行した場合、または認証に3回連続で失敗した場合は、アカウントが一時的に無効となり60分間ログインできなくなります。
                    </p>

                    <hr>

                    <p>
                        この認証コードは本人のみ使用してください。
                        他人に教えないでください。
                    </p>

                    <p>
                        このメールに心当たりがない場合は破棄してください。<br>
                        このメールアドレスは送信専用です。<br>
                        返信しないでください。
                    </p>
                """,
            },
            timeout=10,
        )

        if not response.ok:
                    print(f"Resend API Error: {response.status_code} {response.text}")
        response.raise_for_status()
    except Exception as e:
        print(e)
        raise