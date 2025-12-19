# Guía de Configuración del Bot de Telegram

Esta guía te ayudará a crear tu bot, obtener las credenciales necesarias y configurar el entorno de desarrollo de manera segura.

## 1. Obtener el Token del Bot

Sigue estos pasos para crear tu bot y obtener el token de acceso:

1. **Abrir Telegram**: Entra a tu aplicación de Telegram (móvil o escritorio).

2. **Buscar a BotFather**:
   - En la barra de búsqueda, escribe `BotFather`.
   - Asegúrate de seleccionar el que tiene la insignia de verificado (un check azul).
   
   ![Buscar BotFather](img/Buscar_botfather.jpeg)

3. **Iniciar el chat**:
   - Haz clic en el chat de BotFather.
   - Si es la primera vez, pulsa el botón **Iniciar** o escribe el comando `/start`.

4. **Crear un nuevo bot**:
   - Escribe y envía el comando `/newbot`.

5. **Configurar el bot**:
   - BotFather te pedirá un **nombre** para tu bot (ej. "Mi Super Bot"). Este es el nombre que verán los usuarios.
   - Luego te pedirá un **nombre de usuario** (username). Debe ser único y terminar obligatoriamente en `bot` (ej. "mi_super_proyecto_bot").

   ![Chat con BotFather](img/crear_bot.jpeg)

6. **Obtener el Token**:
   - Una vez completados los pasos anteriores, BotFather te enviará un mensaje de confirmación.
   - En ese mensaje encontrarás tu **token de acceso** (una cadena larga de caracteres).

---

## 2. Configuración de Seguridad (.env)

Por seguridad, nunca debes escribir tus credenciales directamente en el código. Usaremos un archivo `.env`.

1. Crea un archivo llamado `.env` en la raíz del proyecto (puedes guiarte del archivo `.env_example`).
2. Agrega tu token obtenido en el paso anterior:

```env
TELEGRAM_TOKEN=tu_token_aqui_123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11
CHAT_ID=
```

> **Nota**: El archivo `.env` no debe subirse al repositorio (git).

---

## 3. Obtener tu Chat ID

Si no conoces tu ID de chat (necesario para que el bot te envíe mensajes a ti), hemos creado una herramienta para ayudarte.

1. Asegúrate de haber configurado el `TELEGRAM_TOKEN` en tu archivo `.env`.
2. Envía cualquier mensaje a tu bot desde tu cuenta de Telegram (ej. "Hola").
3. Ejecuta el script de ayuda:

```bash
python utils/helper.py
```

**¿Qué hace este script?**
- Conecta con la API de Telegram usando tu token.
- Busca el último mensaje recibido por el bot.
- Te muestra en consola tu **Chat ID**.
- Crea automáticamente una carpeta `data/` si no existe.
- Guarda toda la información del mensaje en un archivo `data/telegram_bot.json` para futura referencia.

4. Una vez tengas el ID (ej. `123456789`), agrégalo a tu archivo `.env`:

```env
CHAT_ID=123456789
```
