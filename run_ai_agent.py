from dotenv import load_dotenv
from mahi_lingo.services.german_tutor_agent import GermanTutorAgent
from mahi_lingo.services.openai_lesson_provider import OpenAILessonProvider
from openai import OpenAI


def main() -> None:
    load_dotenv()

    client = OpenAI()
    provider = OpenAILessonProvider(client)
    agent = GermanTutorAgent(provider)

    topic = input("what would you like to learn in German? ")
    lesson = agent.teach(topic)

    print()
    print(f"Topic: {lesson.topic}")
    print(f"CEFR level: {lesson.cefr_level}")
    print(f"German explanation: {lesson.example_german}")
    print(f"English explanation: {lesson.explanation_english}")
    print(f"German example: {lesson.example_german}")
    print(f"English example: {lesson.example_english}")


if __name__ == "__main__":
    main()