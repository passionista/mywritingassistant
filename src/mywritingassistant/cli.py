import typer
from rich.console import Console
from .llm import ask

app = typer.Typer()
console = Console()


@app.command()
def ask_question(question: str):
    console.print("[bold blue]Blooming ideas...[/bold blue]")
    response = ask(question)
    console.print(response)


if __name__ == "__main__":
    app()