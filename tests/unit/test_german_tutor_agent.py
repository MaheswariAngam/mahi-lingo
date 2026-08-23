from mahi_lingo.domain.lesson_models import GermanLesson
from mahi_lingo.services.german_tutor_agent import GermanTutorAgent


class FakeAIProvider:
    def __init__(self) -> None:
        self.received_topic: str | None = None

    def create_lesson(self, topic: str) -> GermanLesson:
        self.received_topic = topic

        return GermanLesson(
            topic=topic,
            cefr_level="C1",
            explanation_german="Unerlässlich bedeutet unbedingt notwendig.",
            explanation_english="Essential or absolutely necessary.",
            example_german="Vertrauen ist für eine gute Zusammenarbeit unerlässlich.",
            example_english="Trust is essential for good cooperation.",
        )


def test_creates_lesson_for_cleaned_topic() -> None:
    ai_provider = FakeAIProvider()
    agent = GermanTutorAgent(ai_provider)

    lesson = agent.teach(" unerlässlich")

    assert ai_provider.received_topic == "unerlässlich"
    assert lesson.topic == "unerlässlich"
    assert lesson.cefr_level == "C1"
