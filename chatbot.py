"""Logica principal del chatbot: cascada de proveedores con fallback automatico."""

from core.conversation import Conversation

RESPUESTA_PRECONFIGURADA = (
    "Lo siento, ahora mismo ninguno de los proveedores de IA esta disponible. "
    "Vuelve a intentarlo en unos minutos."
)


class Chatbot:
    """Chatbot con fallback automatico entre proveedores.

    Recibe la lista de proveedores en orden de prioridad (OpenAI primero,
    despues Anthropic y por ultimo Google Gemini).
    """

    def __init__(self, providers: list, conversation: Conversation | None = None) -> None:
        self.providers = providers
        self.conversation = conversation or Conversation()

    def ask(self, user_text: str) -> str:
        """Añade la pregunta al historial y devuelve la respuesta completa."""
        self.conversation.add_user(user_text)

        for provider in self.providers:
            chunks: list[str] = []
            try:
                # El bucle va dentro del try porque los errores saltan
                # al leer la respuesta, no al llamar a stream_chat.
                for chunk in provider.stream_chat(self.conversation.messages):
                    print(chunk, end="", flush=True)
                    chunks.append(chunk)

                answer = "".join(chunks)
                if not answer.strip():
                    raise RuntimeError("la respuesta ha llegado vacia")
            except Exception as error:
                print(f"\n[Aviso] {provider.name} ha fallado: {error}")
                continue

            print()
            self.conversation.add_assistant(answer)
            return answer

        # Si llegamos aqui, han fallado todos los proveedores.
        print(RESPUESTA_PRECONFIGURADA)
        self.conversation.add_assistant(RESPUESTA_PRECONFIGURADA)
        return RESPUESTA_PRECONFIGURADA
