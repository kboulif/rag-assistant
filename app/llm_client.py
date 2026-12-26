from dotenv import load_dotenv
from google import genai

MODEL_NAME = "gemini-3.5-flash-lite"
TIMEOUT_SECONDS = 30


def ask_llm(question: str) -> str:
    load_dotenv()
    client = genai.Client()
    interaction = client.interactions.create(
        model=MODEL_NAME,
        input=question,
        timeout=TIMEOUT_SECONDS,
    )
    return interaction.output_text


if __name__ == "__main__":
    print(ask_llm("Explain RAG in one short sentence."))
