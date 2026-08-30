from flask import Blueprint, redirect, render_template, request, url_for
from sqlalchemy import select

from mahi_lingo.extensions import database
from mahi_lingo.repositories.database_models import VocabularyRecord

vocabulary_blueprint = Blueprint(
    "vocabulary",
    __name__,
)


@vocabulary_blueprint.route("/", methods=["GET", "POST"])
def vocabulary_page() -> str:
    error = None

    if request.method == "POST":
        german = request.form.get("german", "").strip()
        english = request.form.get("english", "").strip()

        if not german or not english:
            error = "Please enter both the German word and English meaning."
        else:
            existing_word = database.session.scalar(
                select(VocabularyRecord).order_by(
                    VocabularyRecord.german == german,
                )
            )

            if existing_word is not None:
                error = "This German word already exists."
            else:
                word = VocabularyRecord(
                    german=german,
                    english=english,
                )
                database.session.add(word)
                database.session.commit()

                return redirect(
                    url_for("vocabulary.vocabulary_page")
                )
# Load every saved word and sort them by German word.
    words = database.session.scalars(
            select(VocabularyRecord).order_by(
                VocabularyRecord.german,
            )
        ).all()
# Pass the saved words to the HTML Template
    return render_template(
            "vocabulary.html",
            error=error,
            words=words,
        )