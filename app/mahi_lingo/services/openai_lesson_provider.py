from openai import OpenAI
from pydantic import BaseModel

from mahi_lingo.domain.lesson_models import GermanLesson


class LessonResponse(BaseModel):
    topic: str
    cefr_level: str
    explanation_german: str
    explanation_english: str
    example_german: str
    example_english: str


SYSTEM_PROMPT = (
    "You are a careful German language tutor."
    "Create accurate bilingual lessons for adult learners."
    "Use natural German, clear English, and an appropriate CEFR level."
)


class OpenAILessonProvider:
    def __init__(
        self,
        client: OpenAI,
        model: str = "gpt-5-mini",
    ) -> None:
        self._client = client
        self._model = model

    def create_lesson(self, topic: str) -> GermanLesson:
        response = self._client.responses.parse(
            model=self._model,
            input=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,

                },
                {
                    "role": "user",
                    "content": (
                        "Create a German learning lesson about this topic: "
                        f"{topic}"
                    )
                },

            ],
            text_format=LessonResponse
        )

        lesson = response.output_parsed

        if lesson is None:
            raise RuntimeError("The AI did not return a structured lesson.")

        return GermanLesson(
            topic=lesson.topic,
            cefr_level=lesson.cefr_level,
            explanation_german=lesson.explanation_german,
            explanation_english=lesson.explanation_english,
            example_german=lesson.example_german,
            example_english=lesson.example_english,
        )