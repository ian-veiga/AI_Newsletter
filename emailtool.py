from email.message import EmailMessage
from dotenv import load_dotenv
import os, smtplib

load_dotenv()
email_adress = os.getenv("EMAIL_ADRESS")
email_password = os.getenv("EMAIL_PASSWORD")
destinatarios = os.getenv("DESTINATARIOS")

def send_email(subject, body):
    try:
            msg = EmailMessage()
            msg['Subject'] = subject
            msg['From'] = email_adress
            msg['To'] = destinatarios
            msg.set_content(body)

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(email_adress, email_password)
                smtp.send_message(msg)
            return "Email enviado com sucesso!"
    except Exception as e:
                return f"Erro ao enviar email: {e}"

if __name__ == "__main__":
    subject = "Teste de Envio de Email"
    body = "Este é um email de teste enviado pelo script Python."
    resposta = send_email(subject, body)
    print(resposta)