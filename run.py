import os

from mahi_lingo import create_app


environment = os.getenv(
    "MAHI_LINGO_ENVIRONMENT",
    "development",
)

app = create_app(environment)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5001,
    )