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
    # pipe'dan veri geliyorsa oku
    if not sys.stdin.isatty():
        piped_text = sys.stdin.read().strip()
        if question:
            full_question = f"{question}\n\n{piped_text}"
        else:
            full_question = piped_text
    else:
        if not question:
            console.print("[red]Please provide a question.[/red]")
            raise typer.Exit(1)
        full_question = question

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