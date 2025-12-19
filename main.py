import asyncio
from config.settings import settings
from utils.events import SendMessage
from schemas.events import InputEvent
from utils.helper import get_chats_id

if __name__ == "__main__":
    
    # Listamos los chats para conocer nuestro chat id
    #asyncio.run(get_chats_id())
    
    event_message = InputEvent(
        chat_id=settings.CHAT_ID,
        title="bienvenida",
        message="Probando conexion con el bot de telegram",
        level="INFO"
    )
    
    # enviamos un mensaje
    status_event = asyncio.run(SendMessage.send_alert(event_message))
    
    log = "✅ Mensaje enviado con exito" if status_event == True else "❌ Error al enviar mensaje"
    
    print(log)