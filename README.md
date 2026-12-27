# Chatbot multiproveedor con fallback automatico (plantilla)

Plantilla del reto: chatbot de terminal en Python con cascada de proveedores
OpenAI -> Anthropic Claude -> Google Gemini, historial de conversacion y respuesta
preconfigurada si todos los proveedores fallan.

La estructura ya esta creada; busca los `TODO` en el codigo:

- `providers/openai_provider.py`: llamada con la API Responses de OpenAI en streaming.
- `providers/anthropic_provider.py`: llamada con la API Messages de Anthropic en streaming.
- `providers/gemini_provider.py`: llamada con google-genai en streaming.
- `core/conversation.py`: historial de mensajes en memoria.
- `core/chatbot.py`: logica de fallback entre proveedores y notificaciones al usuario.

`main.py` (la CLI) ya funciona: puedes ejecutarla desde el principio y veras los avisos
de las partes que faltan por implementar.

## Puesta en marcha

1. Crea y activa un entorno virtual e instala dependencias:

```bash
python -m venv .venv
source .venv/bin/activate   # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Crea un archivo `.env` en la raiz del proyecto con tus claves (no lo subas a git):

```
OPENAI_API_KEY=tu_clave
ANTHROPIC_API_KEY=tu_clave
GOOGLE_API_KEY=tu_clave
```

Para entregar la solucion no hace falta incluir el `.env`: mantén tus claves en local.

3. Ejecuta el chatbot:

```bash
python main.py
```
