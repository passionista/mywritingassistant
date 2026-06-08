import sys
import time
import typer
from rich.console import Console
from .llm import ask
from typing import Optional


app = typer.Typer()
console = Console()

THINKING_EMOJIS = ["🌸", "🌸", "🌸"]

@app.command()
def ask_question(
    question: str,
    model: Optional[str] = typer.Option(None, "--model", "-m", help="Model name"),
    temperature: Optional[float] = typer.Option(None, "--temperature", "-t", help="Temperature between 0.0 and 1.0"),
    max_tokens: Optional[int] = typer.Option(None, "--max-tokens", help="Maximum number of tokens"),
):
    console.print(f"[bold blue]Blooming ideas[/bold blue] ", end="")
    for emoji in THINKING_EMOJIS:
        sys.stdout.write(f" {emoji} ")
        sys.stdout.flush()
        time.sleep(1)
    sys.stdout.write("\n")
    
    response = ask(question, model=model, temperature=temperature, max_tokens=max_tokens)
    console.print(response)


if __name__ == "__main__":
    app()