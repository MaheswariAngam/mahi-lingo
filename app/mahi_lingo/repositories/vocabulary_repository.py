from mahi_lingo.domain.models import VocabularyWord


class InMemoryVocabularyRepository:
    def __init__(self) -> None:
        self._words: dict[str, VocabularyWord] = {}

    def add(self, word: VocabularyWord) -> None:
        key = word.german.strip().casefold()
        self._words[key] = word

    def find_by_german(self, german: str) -> VocabularyWord | None:
        key = german.strip().casefold()
        return self._words.get(key)

    def find_all(self) -> list[VocabularyWord]:
        return list(self._words.values())

    