"""Proveedor Anthropic (Claude) usando el SDK oficial en modo streaming."""

from collections.abc import Iterator

from anthropic import Anthropic

# Anthropic obliga a indicar la longitud maxima de la respuesta.
MAX_TOKENS = 4096


class AnthropicProvider:
    """Genera respuestas con la API Messages de Anthropic (streaming)."""

    name = "Anthropic Claude"

    def __init__(self, model: str = "claude-haiku-4-5") -> None:
        self.model = model
        self._client: Anthropic | None = None

    @property
    def client(self) -> Anthropic:
        # Cliente perezoso: lee ANTHROPIC_API_KEY del entorno en el primer uso,
        # de modo que una clave ausente activa el fallback en vez de romper
        # el arranque de la aplicacion.
        if self._client is None:
            self._client = Anthropic()
        return self._client

    def stream_chat(self, messages: list[dict]) -> Iterator[str]:
        """Envia el historial y devuelve la respuesta en trozos."""
        system_parts: list[str] = []
        conversation: list[dict] = []

        for message in messages:
            # Anthropic recibe el mensaje de sistema aparte, no en el historial.
            if message["role"] in ("system", "developer"):
                system_parts.append(message["content"])
            else:
                conversation.append(
                    {"role": message["role"], "content": message["content"]}
                )

        params = {
            "model": self.model,
            "max_tokens": MAX_TOKENS,
            "messages": conversation,
        }
        # Solo enviamos "system" si hay algun mensaje de sistema.
        if system_parts:
            params["system"] = "\n\n".join(system_parts)

        with self.client.messages.stream(**params) as stream:
            yield from stream.text_stream
