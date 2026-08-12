from dataclasses import dataclass

from mahi_lingo.domain.exceptions import InvalidVocabularyWordError


@dataclass(frozen=True, slots=True)
class VocabularyWord:
    german: str
    english: str

    def __post_init__(self) -> None:
        if not self.german.strip():
            raise InvalidVocabularyWordError(
                "The German word must not be empty."
            )

        if not self.english.strip():
            raise InvalidVocabularyWordError(
                "The English meaning must not be empty."
            )