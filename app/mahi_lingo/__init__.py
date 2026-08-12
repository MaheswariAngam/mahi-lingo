from pathlib import Path

from flask import Flask

from mahi_lingo.config import CONFIGURATIONS
from mahi_lingo.extensions import database


def create_app(environment: str = "development") -> Flask:
    configuration = CONFIGURATIONS.get(environment)

    if configuration is None:
        raise ValueError(f"Unknown environment: {environment!r}")

    app = Flask(
        __name__,
        instance_relative_config=True,
    )

    app.config.from_object(configuration)

    create_instance_directory(app)
    initialize_extensions(app)
    register_routes(app)

    return app


def create_instance_directory(app: Flask) -> None:
    instance_directory = Path(app.instance_path)
    instance_directory.mkdir(parents=True, exist_ok=True)


def initialize_extensions(app: Flask) -> None:
    database.init_app(app)


def register_routes(app: Flask) -> None:
    @app.get("/health")
    def health_check() -> dict[str, str]:
        return {
            "application": "MahiLingo",
            "status": "healthy",
        }