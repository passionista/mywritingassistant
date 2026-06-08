from anthropic import Anthropic
from .config import config

client = Anthropic(api_key=config.anthropic_api_key)


def ask(question: str) -> str:
    response = client.messages.create(
        model=config.model,
        max_tokens=config.max_tokens,
        messages=[
            {"role": "user", "content": question}
        ]
    )
    return response.content[0].text