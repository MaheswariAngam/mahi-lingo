from pathlib import Path  # works with folder path

from flask import Flask  # Imports the Flask application class

from mahi_lingo.config import CONFIGURATIONS, INSTANCE_DIRECTORY  # imports app settings
from mahi_lingo.extensions import database  # Imports the database object
from mahi_lingo.repositories.database_models import VocabularyRecord  # DB Table
from mahi_lingo.web.vocabulary_routes import vocabulary_blueprint  # Web routes


def create_app(environment: str = "development") -> Flask:
    # Select the configuration for development, testing, or production
    configuration = CONFIGURATIONS.get(environment)

    if configuration is None: # Check whether the environment exists
        raise ValueError(f"Unknown environment: {environment!r}")

    app = Flask(
        __name__, # Tells Flask where the application  package is
        instance_relative_config=True, # Enables the instance folder
        instance_path=str(INSTANCE_DIRECTORY)
    )

    app.config.from_object(configuration) #Loads the selected settings

    create_instance_directory(app) # Creates the instance folder
    initialize_extensions(app) # Connects SQLAlchemy to Flask
    create_database_tables(app) # Creates the vocabulary table
    register_routes(app) # Connects URLs to Python functions

    return app #Returns the completed Flask application


def create_instance_directory(app: Flask) -> None:
    instance_directory = Path(app.instance_path) #Gets instance-folder path
    instance_directory.mkdir(parents=True, exist_ok=True) # Creates folder


def initialize_extensions(app: Flask) -> None:
    database.init_app(app) # Connects the database to this Flask app

def create_database_tables(app: Flask) -> None:
    with app.app_context(): # Makes the Flask app active temporarily
        VocabularyRecord.metadata.create_all(
            bind=database.engine, # Uses the configured SQLite database
        )

def register_routes(app: Flask) -> None:
    app.register_blueprint(vocabulary_blueprint) # Registers the "/" page

    @app.get("/health")
    def health_check() -> dict[str, str]:
        return {
            "application": "MahiLingo",
            "status": "healthy",
        }