from schemas.events import InputEvent

def message_event_html(emoji, event_data:InputEvent):
    
    """ Formatea el mensaje con HTML """
    text = (
            f"{emoji} <b>{event_data.title}</b>\n\n"
            f"<b>Estado:</b> {event_data.level}\n"
            f"<b>Mensaje:</b> <code>{event_data.message}</code>"
        )
    
    return text