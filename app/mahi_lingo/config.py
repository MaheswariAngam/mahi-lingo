from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
INSTANCE_DIRECTORY = PROJECT_ROOT / "instance"


class BaseConfig:
    SECRET_KEY = "change-this-before-production"

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JSON_SORT_KEYS = False


class DevelopmentConfig(BaseConfig):
    DEBUG = True

    SQLALCHEMY_DATABASE_URI = (
        f"sqlite:///{INSTANCE_DIRECTORY / 'mahi_lingo.db'}"
    )


class TestingConfig(BaseConfig):
    TESTING = True

    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


class ProductionConfig(BaseConfig):
    DEBUG = False

    SQLALCHEMY_DATABASE_URI = (
        f"sqlite:///{INSTANCE_DIRECTORY / 'mahi_lingo.db'}"
    )

CONFIGURATIONS = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}