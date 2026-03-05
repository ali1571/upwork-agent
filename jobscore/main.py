from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich import box

from config import load_api_key
from scorer import score_job
from proposal import generate_proposal
from formatter import render_all

console = Console()


def get_multiline_input() -> str:
    """Collect multiline paste input. User types @@ on a new line to submit."""
    console.print("[dim]Paste the job posting below. Type [bold]@@[/bold] on a new line and press Enter to submit.[/dim]")
    console.print()

    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "@@":
            break
        lines.append(line)

    return "\n".join(lines).strip()


def main():
    # Verify API key on startup
    try:
        load_api_key()
    except (ValueError, Exception) as e:
        console.print(f"[bold red][error][/bold red] {e}")
        raise SystemExit(1)

    # Welcome banner
    console.print()
    console.print(Panel(
        Text.assemble(
            Text("JOBSCORE\n", style="bold cyan", justify="center"),
            Text("Upwork Intelligence Agent\n", style="cyan", justify="center"),
            Text("by Ali", style="dim", justify="center"),
        ),
        box=box.DOUBLE_EDGE,
        style="cyan",
        padding=(1, 4),
    ))
    console.print("[dim]Score any Upwork job posting in seconds.[/dim]")
    console.print()

    while True:
        # Get job posting
        job_posting = get_multiline_input()

        if not job_posting:
            console.print("[bold yellow][!] No input detected. Please paste a job posting.[/bold yellow]")
            console.print()
            continue

        # Score
        console.print()
        console.print("[dim]Scoring job posting...[/dim]")
        try:
            score = score_job(job_posting)
        except SystemExit:
            console.print("[bold red][error] Scoring failed. Check the output above.[/bold red]")
            score = None

        # Proposal
        if score:
            console.print("[dim]Generating proposal...[/dim]")
            try:
                proposal = generate_proposal(job_posting, score)
            except Exception as e:
                console.print(f"[bold red][error] Proposal generation failed: {e}[/bold red]")
                proposal = "[Proposal generation failed]"

            render_all(score, proposal)
        else:
            console.print("[bold red]Skipping proposal due to scoring failure.[/bold red]")

        # Loop
        console.print()
        again = input("Score another job? (y/n): ").strip().lower()
        if again != "y":
            console.print()
            console.print("[bold cyan]Good luck out there. - Ali[/bold cyan]")
            console.print()
            break

        console.print()


if __name__ == "__main__":
    main()
