from typing import Protocol

from mahi_lingo.domain.lesson_models import GermanLesson

class AIProvider(Protocol):
    def create_lesson(self, topic: str) -> GermanLesson:
        ...