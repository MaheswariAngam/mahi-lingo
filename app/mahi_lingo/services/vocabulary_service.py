from mahi_lingo.domain.models import VocabularyWord
from mahi_lingo.repositories.vocabulary_repository import (
    InMemoryVocabularyRepository
)
class VocabularyService:
    def __init__(
        self,
        repository: InMemoryVocabularyRepository
    ) -> None:
        self._repository = repository

    def add_word(self, german: str, english: str) -> VocabularyWord:
        word = VocabularyWord(
            german=german,
            english=english
        )
        self._repository.add(word)
        return word