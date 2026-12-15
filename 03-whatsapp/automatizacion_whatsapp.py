import pywhatkit
NUMERO_CELULAR = "+51999999999"

MENSAJE = (
    "Hola equipo, soy Daniela. Este es un mensaje automatizado desde Python"
    " para nuestro proyecto de herramientas de comunicación."
)


def enviar_whatsapp():
  print("Abriendo WhatsApp Web y preparando el envío...")
  # wait_time=15 espera 15 segundos a que cargue WhatsApp Web antes de enviar
  pywhatkit.sendwhatmsg_instantly(
      phone_no=NUMERO_CELULAR, message=MENSAJE, wait_time=15, tab_close=True
  )
  print("¡Mensaje enviado con éxito a WhatsApp!")


if __name__ == "__main__":
  enviar_whatsapp()