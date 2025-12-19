import httpx,asyncio,json,os,sys

# Agregamos el directorio raíz al path para poder importar config
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.settings import settings


URL =f"https://api.telegram.org/bot{settings.TELEGRAM_TOKEN.strip()}/getUpdates" 

def write_json(data: dict):
    """ Guardo los mensajes recibidos por el bot en un json"""
    
    # Validammos que exista la carpeta
    if not os.path.exists("data"):
        os.makedirs("data")
        
    # Escribimos el json
    with open("data/telegram_bot.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    
async def get_chats_id(url:str = URL) -> str:
    """ Obtiene el ultimo mensaje que recibio el bot"""
    try:
        async with httpx.AsyncClient() as client:
            # Enviamos la solicitud
            response = await client.get(url)
            data = response.json() # Obtenemos el json
            
            # Validamos
            if not data:
                print("⚠️ El bot no ha recibido ningun mensaje")
                return None
            
            # Guardamos el json
            write_json(data)
            
            # Accedemos al último mensaje recibido
            ultimo_mensaje = data["result"][-1]
            chat_id = ultimo_mensaje["message"]["chat"]["id"]
            nombre = ultimo_mensaje["message"]["chat"].get("first_name", "Usuario")
            apellido = ultimo_mensaje["message"]["chat"].get("last_name","")
            usuario = f"{nombre} {apellido}"
            mensaje = ultimo_mensaje["message"].get("text","No se encontro")
            
            print(f"✅ ¡ID Encontrado!")
            print(f"👤 Usuario: {usuario}")
            print(f"🆔 Chat ID: {chat_id}")
            print(f"📧 Mensaje: {mensaje}")
            return chat_id
        
    except Exception as e:
        print(f"❌ Error al conectar con Telegram: {e}")
        
if __name__ == "__main__":    
    asyncio.run(get_chats_id())