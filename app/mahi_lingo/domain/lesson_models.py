from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class GermanLesson:
    topic: str
    cefr_level: str
    explanation_german: str
    explanation_english: str
    example_german: str
    example_english: str
