"""Gestion del historial de conversacion en memoria."""


class Conversation:
    """Mantiene el historial completo de mensajes usuario-asistente.

    Los mensajes se guardan como diccionarios {"role": ..., "content": ...}
    para poder enviarlos directamente a los SDKs de los proveedores.
    """

    def __init__(self, system_prompt: str | None = None) -> None:
        self._messages: list[dict] = []
        if system_prompt:
            self._messages.append({"role": "developer", "content": system_prompt})

    @property
    def messages(self) -> list[dict]:
        """Devuelve una copia del historial completo."""
        # Copiamos tambien cada mensaje para evitar mutaciones externas.
        return [dict(message) for message in self._messages]

    def add_user(self, content: str) -> None:
        """Añade el mensaje del usuario al historial."""
        self._messages.append({"role": "user", "content": content})

    def add_assistant(self, content: str) -> None:
        """Añade la respuesta del asistente al historial."""
        self._messages.append({"role": "assistant", "content": content})
