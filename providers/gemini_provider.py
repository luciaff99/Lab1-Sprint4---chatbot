"""Proveedor Google Gemini usando el SDK google-genai en modo streaming."""

from collections.abc import Iterator

from google import genai
from google.genai import types


class GeminiProvider:
    """Genera respuestas con la API de Google Gemini (streaming)."""

    name = "Google Gemini"

    def __init__(self, model: str = "gemini-flash-latest") -> None:
        self.model = model
        self._client: genai.Client | None = None

    @property
    def client(self) -> genai.Client:
        # Cliente perezoso: lee GOOGLE_API_KEY (o GEMINI_API_KEY) del entorno
        # en el primer uso, de modo que una clave ausente activa el fallback
        # en vez de romper el arranque de la aplicacion.
        if self._client is None:
            self._client = genai.Client()
        return self._client

    def stream_chat(self, messages: list[dict]) -> Iterator[str]:
        """Envia el historial y devuelve la respuesta en trozos."""
        system_parts: list[str] = []
        contents: list[types.Content] = []

        for message in messages:
            role = message["role"]
            text = message["content"]

            # Gemini recibe el mensaje de sistema aparte, no en el historial.
            if role in ("system", "developer"):
                system_parts.append(text)
                continue

            # Gemini llama "model" a lo que otros proveedores llaman "assistant".
            contents.append(
                types.Content(
                    role="model" if role == "assistant" else "user",
                    parts=[types.Part(text=text)],
                )
            )

        config = types.GenerateContentConfig(
            system_instruction="\n\n".join(system_parts) or None,
        )

        stream = self.client.models.generate_content_stream(
            model=self.model,
            contents=contents,
            config=config,
        )

        for chunk in stream:
            # Algunos chunks llegan sin texto (por ejemplo, el ultimo).
            if chunk.text:
                yield chunk.text
