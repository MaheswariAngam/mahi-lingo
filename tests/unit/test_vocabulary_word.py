import pytest

from mahi_lingo.domain.exceptions import InvalidVocabularyWordError
from mahi_lingo.domain.models import VocabularyWord


def test_creates_valid_vocabulary_word() -> None:
    word = VocabularyWord(
        german="das Wasser",
        english="water",
    )

    assert word.german == "das Wasser"
    assert word.english == "water"


def test_rejects_empty_german_word() -> None:
    with pytest.raises(
        InvalidVocabularyWordError,
        match="The German word must not be empty.",
    ):
        VocabularyWord(
            german="",
            english="water",
        )


def test_rejects_empty_english_meaning() -> None:
    with pytest.raises(
        InvalidVocabularyWordError,
        match="The English meaning must not be empty.",
    ):
        VocabularyWord(
            german="das Wasser",
            english="",
        )