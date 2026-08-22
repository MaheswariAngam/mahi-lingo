from mahi_lingo.domain.models import VocabularyWord
from mahi_lingo.repositories.vocabulary_repository import (
    InMemoryVocabularyRepository,
)

def test_adds_and_finds_vocabulary_word() -> None:
    repository = InMemoryVocabularyRepository()
    word = VocabularyWord(
        german="das Buch",
        english="the book",
    )
    repository.add(word)
    result = repository.find_by_german("DAS BUCH")
    assert result == word

def test_returns_none_when_word_is_not_found() -> None:
    repository = InMemoryVocabularyRepository()

    result = repository.find_by_german("das Auto")

    assert result is None