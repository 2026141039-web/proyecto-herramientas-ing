import requests
import json

WEBHOOK_URL = "TU_WEBHOOK_URL_AQUI"
mensaje = {
    "text": "🚨 *Alerta Académica - Proyecto UNH*\n• *Módulo:* Notificaciones Automáticas\n• *Estado:* Operativo y probado con éxito\n• *Responsable:* Jherson Acero Ayllon - Slack"
}

respuesta = requests.post(
    WEBHOOK_URL,
    data=json.dumps(mensaje),
    headers={"Content-Type": "application/json"}
)

if respuesta.status_code == 200:
    print("Mensaje enviado con éxito. Código: 200")
else:
    print(f"Error al enviar el mensaje. Código: {respuesta.status_code} - {respuesta.text}")