from anthropic import Anthropic
from .config import config
from typing import Optional

client = Anthropic(api_key=config.anthropic_api_key)


def ask(
    question: str, 
    model: Optional[str] = None, 
    temperature: Optional[str] = None, 
    max_tokens: Optional[str]=None,
) -> str:
    response = client.messages.create(
        model=model or config.model,
        temperature=temperature or config.temperature,
        max_tokens=max_tokens or config.max_tokens,
        messages=[
            {"role": "user", "content": question}
        ]
    )
    return response.content[0].text