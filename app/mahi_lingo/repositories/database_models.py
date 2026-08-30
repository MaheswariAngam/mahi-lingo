from mahi_lingo.extensions import database


class VocabularyRecord(database.Model):
    __tablename__ = "vocabulary_words"

    id = database.Column(
        database.Integer,
        primary_key=True,
    )
    german = database.Column(
        database.String(200),
        unique=True,
        nullable=False,
    )
    english = database.Column(
        database.String(200),
        nullable=False,
    )