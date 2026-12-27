"""Proveedor OpenAI usando la API Responses en modo streaming."""

from collections.abc import Iterator

from openai import OpenAI


class OpenAIProvider:
    """Genera respuestas con la API Responses de OpenAI (streaming)."""

    name = "OpenAI"

    def __init__(self, model: str = "gpt-5.4-mini") -> None:
        self.model = model
        self._client: OpenAI | None = None

    @property
    def client(self) -> OpenAI:
        # Cliente perezoso: lee OPENAI_API_KEY del entorno en el primer uso.
        # Si la clave falta, la excepcion salta al pedir la respuesta y la
        # captura la logica de fallback (en lugar de romper el arranque).
        if self._client is None:
            self._client = OpenAI()
        return self._client

    def stream_chat(self, messages: list[dict]) -> Iterator[str]:
        """Envia el historial completo y va devolviendo la respuesta en trozos."""
        stream = self.client.responses.create(
            model=self.model,
            input=messages,
            stream=True,
        )

        for event in stream:
            if event.type == "response.output_text.delta":
                yield event.delta
            elif event.type == "response.failed":
                # Lanzamos el error para que el fallback pueda capturarlo.
                error = event.response.error
                detail = error.message if error else "error desconocido"
                raise RuntimeError(f"OpenAI no pudo completar la respuesta: {detail}")
            elif event.type == "error":
                raise RuntimeError(f"Error de OpenAI: {event.message}")
