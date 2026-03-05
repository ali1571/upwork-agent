from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.rule import Rule
from rich import box

console = Console()


def _score_color(score: int) -> str:
    if score >= 7:
        return "bold green"
    if score >= 4:
        return "bold yellow"
    return "bold red"


def _verdict_color(verdict: str) -> str:
    mapping = {
        "Excellent Opportunity": "bold green",
        "Strong Opportunity": "green",
        "Moderate Opportunity": "bold yellow",
        "Low Priority": "bold red",
        "Skip": "red",
    }
    return mapping.get(verdict, "white")


def print_header():
    console.print()
    console.print(Panel(
        Text("JOBSCORE - Upwork Intelligence Agent", justify="center", style="bold cyan"),
        subtitle="[dim]by Ali[/dim]",
        box=box.DOUBLE_EDGE,
        style="cyan",
    ))


def print_score(score: dict):
    overall = score.get("overall_score", 0)
    verdict = score.get("verdict", "Unknown")
    color = _score_color(overall)

    console.print()
    console.print(Rule("[bold white]SCORE[/bold white]"))
    console.print()

    # Big score number
    score_text = Text(str(overall), style=f"{color} bold", justify="center")
    console.print(Panel(
        Text.assemble(
            Text(f"  {overall} / 10  ", style=f"{color}", justify="center"),
        ),
        title="[bold white]Win Probability Score[/bold white]",
        subtitle=f"[{_verdict_color(verdict)}]{verdict}[/{_verdict_color(verdict)}]",
        box=box.HEAVY,
        expand=False,
        padding=(1, 6),
    ))


def print_breakdown(score: dict):
    breakdown = score.get("breakdown", {})

    console.print()
    console.print(Rule("[bold white]BREAKDOWN[/bold white]"))
    console.print()

    table = Table(
        box=box.SIMPLE_HEAVY,
        show_header=True,
        header_style="bold white",
        expand=True,
    )
    table.add_column("Category", style="dim white", width=22)
    table.add_column("Score", justify="center", width=8)
    table.add_column("Reason", style="white")

    labels = {
        "budget_quality": "Budget Quality",
        "client_seriousness": "Client Seriousness",
        "competition_level": "Competition Level",
        "scope_clarity": "Scope Clarity",
        "skill_match": "Skill Match",
    }

    for key, label in labels.items():
        item = breakdown.get(key, {})
        s = item.get("score", 0)
        reason = item.get("reason", "")
        score_display = Text(str(s), style=_score_color(s))
        table.add_row(label, score_display, reason)

    console.print(table)


def print_flags(score: dict):
    red_flags = score.get("red_flags", [])
    green_flags = score.get("green_flags", [])

    console.print()
    console.print(Rule("[bold white]FLAGS[/bold white]"))
    console.print()

    if green_flags:
        green_text = Text()
        for flag in green_flags:
            green_text.append(f"  [+]  {flag}\n", style="green")
        console.print(Panel(green_text, title="[bold green]Green Flags[/bold green]", box=box.ROUNDED, border_style="green"))

    if red_flags:
        red_text = Text()
        for flag in red_flags:
            red_text.append(f"  [x]  {flag}\n", style="red")
        console.print(Panel(red_text, title="[bold red]Red Flags[/bold red]", box=box.ROUNDED, border_style="red"))


def print_proposal(proposal: str):
    console.print()
    console.print(Rule("[bold white]PROPOSAL[/bold white]"))
    console.print()
    console.print(Panel(
        proposal,
        title="[bold cyan]Generated Proposal | Ali[/bold cyan]",
        box=box.ROUNDED,
        border_style="cyan",
        padding=(1, 2),
    ))


def render_all(score: dict, proposal: str):
    print_header()
    print_score(score)
    print_breakdown(score)
    print_flags(score)
    print_proposal(proposal)
    console.print()