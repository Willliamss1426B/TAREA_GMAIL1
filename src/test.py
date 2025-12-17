import smtplib
from email.message import EmailMessage

def test_envio_email():
    msg = EmailMessage()
    msg.set_content("Correo de prueba desde GitHub Actions")
    msg["Subject"] = "Test Email"
    msg["From"] = "test@ejemplo.com"
    msg["To"] = "destino@ejemplo.com"

    with smtplib.SMTP("localhost", 1025) as server:
        server.send_message(msg)

    assert True
