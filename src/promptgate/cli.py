"""Promptgate CLI (minimal stub)."""

from __future__ import annotations

import typer

from promptgate import __version__

app = typer.Typer(
    name="promptgate",
    help="Eval-gated prompt management for LLM teams.",
    add_completion=False,
    no_args_is_help=True,
)


@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    version: bool = typer.Option(
        False,
        "--version",
        "-v",
        help="Show the promptgate version and exit.",
        is_eager=True,
    ),
) -> None:
    """Eval-gated prompt management for LLM teams."""
    if version:
        typer.echo(f"promptgate {__version__}")
        raise typer.Exit()
