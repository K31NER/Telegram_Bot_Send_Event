import httpx
from config.settings import settings
from schemas.events import InputEvent
from utils.format import message_event_html

URL_SEND = f"https://api.telegram.org/bot{settings.TELEGRAM_TOKEN.strip()}/sendMessage"

class SendMessage:
    
    @staticmethod
    async def _send(payload: dict) -> bool:
        """ Envia el mensaje al usuario finaln"""
        
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.post(URL_SEND, json=payload)
                resp.raise_for_status()
                return True
            except Exception as e:
                print(f"Error enviando a Telegram: {e}")
                return False
    
    @staticmethod
    async def send_alert(event_data: InputEvent):
        """
        Envia alartas al usuario
        """
        
        # Emojis según el nivel de importancia
        iconos = {"INFO": "ℹ️", "ALERTA": "⚠️", "ERROR": "🚨", "EXITO": "✅"}
        emoji = iconos.get(event_data.level, "🔔")
        
        # Parsemos el texto
        texto_final = message_event_html(emoji,event_data)
        
        payload = {
            "chat_id": event_data.chat_id,
            "text": texto_final,
            "parse_mode": "HTML"
        }
        
        return await SendMessage._send(payload)