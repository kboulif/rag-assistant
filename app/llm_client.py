from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

MODEL_NAME = "gemini-3.5-flash-lite"
TIMEOUT_SECONDS = 30


class Answer(BaseModel):
    answer: str
    keywords: list[str]


def ask_llm(question: str) -> Answer:
    load_dotenv()
    client = genai.Client()
    interaction = client.interactions.create(
        model=MODEL_NAME,
        input=question,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Answer.model_json_schema(),
        },
        timeout=TIMEOUT_SECONDS,
    )
    return Answer.model_validate_json(interaction.output_text)


if __name__ == "__main__":
    print(ask_llm("Explain RAG in one short sentence.").model_dump_json(indent=2))
