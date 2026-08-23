from mahi_lingo.domain.lesson_models import GermanLesson
from mahi_lingo.services.ai_provider import AIProvider

class GermanTutorAgent:
    def __init__(self, ai_provider: AIProvider) -> None:
        self._ai_provider = ai_provider

    def teach(self, topic: str) -> GermanLesson:
        cleaned_topic = topic.strip()

        if not cleaned_topic:
            raise ValueError("The learning topic must not be empty")

        return self._ai_provider.create_lesson(cleaned_topic)
    