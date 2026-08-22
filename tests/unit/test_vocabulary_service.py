from mahi_lingo.repositories.vocabulary_repository import (
    InMemoryVocabularyRepository,
)
from mahi_lingo.services.vocabulary_service import VocabularyService

def test_adds_vocabulary_word() -> None:
    repository = InMemoryVocabularyRepository()
    service = VocabularyService(repository)

    word = service.add_word(
        german="die Sprache",
        english="the language",
    )

    assert word.german == "die Sprache"
    assert word.english == "the language"
    assert repository.find_by_german("die Sprache") == word