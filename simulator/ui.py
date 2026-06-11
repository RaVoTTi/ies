import time
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from typing import List, Dict, Tuple, Optional

from state import GameState
from events import Event, EventOption
from config import (
    get_texts,
    get_variable_name,
    get_variable_display_max,
    get_all_variable_keys,
    get_category_name,
    get_category_color,
    get_category_icon,
    get_value_color,
    get_health_color,
    get_config,
    get_phase_info,
    get_event_cycle_info,
    get_animation_config,
)

console = Console()


def clear_screen():
    console.clear()


def type_text(text: str, style: str = "", delay: float = 0.03):
    for char in text:
        console.print(char, end="", style=style)
        time.sleep(delay)
    console.print()


def animated_bar(old_value: int, new_value: int, max_val: int = 100, color: str = "green"):
    bar_len = int((new_value / max_val) * 25)
    bar_len = max(0, min(25, bar_len))
    bar = "█" * bar_len + "░" * (25 - bar_len)
    console.print(f"  [{color}]{bar}[/{color}] {new_value}")


def show_intro(business_name: str = "Empresa de Suministros Mineros"):
    texts = get_texts()
    intro = texts["intro"]
    
    clear_screen()
    
    console.print()
    console.print(Panel(
        Text(intro["title"], style="bold white on blue", justify="center"),
        box=box.DOUBLE_EDGE,
        expand=False
    ))
    console.print()
    console.print(f"  [dim italic]{intro['subtitle']}[/dim italic]")
    console.print()
    
    for line in intro["narrative_intro"]:
        console.print(f"  [bold]{line}[/bold]")
        time.sleep(0.3)
    
    console.print()
    console.print(f"  [bold]{intro['business_label']}:[/bold] {business_name}")
    console.print(f"  [bold]{intro['month_label']}:[/bold] {intro['month_label']} 1")
    console.print()
    console.print(f"  [dim]{intro['objective']}[/dim]")
    console.print(f"  [dim]{intro['warning']}[/dim]")
    console.print()
    console.print(f"  [bold yellow]{intro['start_prompt']}[/bold yellow]", end="")
    input()


def show_phase_intro(phase: int):
    texts = get_texts()
    phase_info = get_phase_info(phase)
    phase_texts = texts["phases"][str(phase)]
    
    clear_screen()
    console.print()
    console.print(Panel(
        Text(phase_texts["title"], style=f"bold white on {phase_info['color']}", justify="center"),
        box=box.DOUBLE_EDGE,
        expand=False
    ))
    console.print()
    console.print(f"  [dim]{phase_texts['description']}[/dim]")
    console.print()
    console.print(f"  [italic]{phase_texts['narrative']}[/italic]")
    console.print()
    console.print(f"  [bold yellow]Presiona ENTER para continuar...[/bold yellow]", end="")
    input()


def show_state(state: GameState):
    texts = get_texts()
    config = get_config()
    
    table = Table(box=None, show_header=False, expand=False, padding=(0, 2))
    table.add_column("Variable", style="bold cyan", width=15)
    table.add_column("Valor", justify="right", width=5)
    table.add_column("Barra", width=25)

    var_keys = get_all_variable_keys()
    
    for key in var_keys:
        name = get_variable_name(key)
        value = getattr(state, key)
        display_max = get_variable_display_max(key)
        color_logic = config["variables"][key]["color_logic"]
        color = get_value_color(value, color_logic)

        bar_val = min(value, display_max)
        bar_len = int((bar_val / display_max) * 25)
        bar = "█" * bar_len + "░" * (25 - bar_len)
        
        display_value = str(value)
        if value > display_max:
            display_value = f"{value} [dim](MAX)[/dim]"
        
        table.add_row(
            name,
            f"[{color}]{display_value}[/{color}]",
            f"[{color}]{bar}[/{color}]",
        )

    health = state.get_health_score()
    health_color = get_health_color(health)
    health_label = state.get_health_label()
    
    console.print(Panel(table, title=f"[bold]{texts['state']['panel_title']}[/bold]", border_style="blue"))
    console.print(f"  [bold {health_color}]Salud: {health}/100 - {health_label}[/bold {health_color}]")


def show_event(event: Event, event_number: int, total_events: int):
    clear_screen()
    
    color = get_category_color(event.category)
    icon = get_category_icon(event.category)
    category_label = get_category_name(event.category)

    console.print(f"  [dim]Evento {event_number}/{total_events}[/dim]")
    console.print()
    console.print(
        Panel(
            f"[bold {color}]{icon} {category_label}[/bold {color}]",
            box=box.SIMPLE,
            expand=False,
        )
    )
    console.print()
    console.print(f"  [bold white]{event.title}[/bold white]")
    console.print()
    console.print(f"  {event.description}")
    console.print()


def show_options(event: Event) -> str:
    texts = get_texts()
    event_texts = texts["event"]
    
    if event.time_pressure:
        console.print(f"  [bold red]⚠ {event_texts['time_pressure']}[/bold red]")
        console.print()
    
    console.print(f"  [bold]{event_texts['decision_prompt']}[/bold]")
    console.print()

    for i, option in enumerate(event.options, 1):
        console.print(f"    [bold cyan][{i}][/bold cyan] {option.text}")

    console.print()
    console.print(f"  [bold yellow]{event_texts['vote_prompt']}[/bold yellow] ", end="")

    while True:
        try:
            choice = input().strip()
            if choice in ["1", "2", "3"] and int(choice) <= len(event.options):
                return event.options[int(choice) - 1].id
            console.print(f"  [red]{event_texts['invalid_choice']}[/red] ", end="")
        except (ValueError, EOFError):
            console.print(f"  [red]{event_texts['invalid_choice_short']}[/red] ", end="")


def show_outcome(
    state_before: GameState,
    state_after: GameState,
    event: Event,
    option: EventOption,
):
    texts = get_texts()
    outcome_texts = texts["outcome"]
    config = get_config()
    
    clear_screen()
    console.print()
    console.print(Panel(f"[bold]{outcome_texts['panel_title']}[/bold]", box=box.SIMPLE, expand=False))
    console.print()
    
    console.print(f"  [dim]{option.outcome}[/dim]")
    console.print()
    time.sleep(0.5)
    
    console.print("  [bold]Impacto:[/bold]")
    console.print()
    
    for key, delta in option.effects.items():
        if delta != 0:
            name = get_variable_name(key)
            before = getattr(state_before, key)
            after = getattr(state_after, key)

            color_logic = config["variables"][key]["color_logic"]
            if color_logic == "inverse":
                delta_color = "green" if delta < 0 else "red"
            else:
                delta_color = "green" if delta > 0 else "red"

            delta_str = f"+{delta}" if delta > 0 else str(delta)
            
            console.print(f"    {name}: [bold {delta_color}]{delta_str}[/bold {delta_color}]  [dim]({before} → {after})[/dim]")
            time.sleep(0.2)

    console.print()
    
    health = state_after.get_health_score()
    health_color = get_health_color(health)
    health_label = state_after.get_health_label()
    console.print(f"  [bold {health_color}]Salud del Negocio: {health}/100 - {health_label}[/bold {health_color}]")
    console.print()
    console.print(f"  [bold yellow]{outcome_texts['continue_prompt']}[/bold yellow]", end="")
    input()


def show_ai_moment(event: Event):
    texts = get_texts()
    
    if event.ai_mode == "diagnostic":
        show_ai_diagnostic(event, texts)
    elif event.ai_mode == "risk":
        show_ai_risk(event, texts)
    elif event.ai_mode == "blind":
        show_ai_blind(event, texts)
    
    if event.dataset_variables:
        show_dataset_builder(event, texts)


def show_ai_diagnostic(event: Event, texts: Dict):
    ai_texts = texts["ai_moments"]["diagnostic"]
    
    clear_screen()
    console.print()
    console.print(Panel(f"[bold magenta]{ai_texts['panel_title']}[/bold magenta]", box=box.SIMPLE, expand=False))
    console.print()
    console.print(f"  [bold]{ai_texts['intro_text']}[/bold]")
    console.print()

    if event.ai_questions:
        for i, q in enumerate(event.ai_questions, 1):
            console.print(f"    [cyan]{i}. {q}[/cyan]")
            time.sleep(0.3)

    console.print()
    console.print(f"  [dim]{ai_texts['note_1']}[/dim]")
    console.print(f"  [dim]{ai_texts['note_2']}[/dim]")
    console.print()
    console.print(f"  [bold yellow]{ai_texts['continue_prompt']}[/bold yellow]", end="")
    input()


def show_ai_risk(event: Event, texts: Dict):
    ai_texts = texts["ai_moments"]["risk"]
    
    clear_screen()
    console.print()
    console.print(Panel(f"[bold yellow]{ai_texts['panel_title']}[/bold yellow]", box=box.SIMPLE, expand=False))
    console.print()
    console.print(f"  [bold]{ai_texts['intro_text']}[/bold]")
    console.print()

    if event.ai_risk_message:
        console.print(f"    [yellow]⚠ {event.ai_risk_message}[/yellow]")
        time.sleep(0.5)

    console.print()
    console.print(f"  [dim]{ai_texts['note_1']}[/dim]")
    console.print(f"  [dim]{ai_texts['note_2']}[/dim]")
    console.print()
    console.print(f"  [bold yellow]{ai_texts['continue_prompt']}[/bold yellow]", end="")
    input()


def show_ai_blind(event: Event, texts: Dict):
    ai_texts = texts["ai_moments"]["blind"]
    
    clear_screen()
    console.print()
    console.print(Panel(f"[bold red]{ai_texts['panel_title']}[/bold red]", box=box.SIMPLE, expand=False))
    console.print()
    console.print(f"  [bold]{ai_texts['intro_text']}[/bold]")
    console.print()

    if event.ai_blind_message:
        console.print(f"    [red]✖ {event.ai_blind_message}[/red]")
        time.sleep(0.5)

    console.print()
    console.print(f"  [dim]{ai_texts['note_1']}[/dim]")
    console.print(f"  [dim]{ai_texts['note_2']}[/dim]")
    console.print()
    console.print(f"  [bold yellow]{ai_texts['continue_prompt']}[/bold yellow]", end="")
    input()


def show_dataset_builder(event: Event, texts: Dict):
    ds_texts = texts["ai_moments"]["dataset_builder"]
    
    clear_screen()
    console.print()
    console.print(Panel(f"[bold cyan]{ds_texts['panel_title']}[/bold cyan]", box=box.SIMPLE, expand=False))
    console.print()
    console.print(f"  [bold]{ds_texts['intro_text']}[/bold]")
    console.print()

    table = Table(box=box.SIMPLE, show_header=True, expand=False)
    table.add_column(ds_texts["headers"]["variable"], style="dim")
    table.add_column(ds_texts["headers"]["status"], justify="center")

    if event.dataset_variables:
        for var in event.dataset_variables:
            if var.status == "ok":
                status = f"[bold green]{ds_texts['status_ok']}[/bold green]"
            else:
                status = f"[bold red]{ds_texts['status_missing']}[/bold red]"
            table.add_row(var.name, status)

    console.print(Panel(table, title=ds_texts["table_title"]))
    console.print()
    console.print(f"  [bold cyan]{ds_texts['prompt']}[/bold cyan]")
    console.print()
    console.print(f"  [bold yellow]{ds_texts['continue_prompt']}[/bold yellow]", end="")
    input()


def show_reflection(event: Event):
    texts = get_texts()
    lesson_texts = texts["lessons"]
    
    console.print()
    console.print(Panel(
        f"[bold green]{lesson_texts['emergent_format']}[/bold green]",
        title="[bold]Reflexion[/bold]",
        border_style="green",
        expand=False,
    ))
    console.print()
    console.print(f"  [bold cyan]{event.reflection_question}[/bold cyan]")
    console.print()
    console.print(f"  [bold yellow]{lesson_texts['continue_prompt']}[/bold yellow]", end="")
    input()


def show_final(state: GameState, events_completed: int):
    texts = get_texts()
    final_texts = texts["final"]
    
    clear_screen()
    console.print()
    console.print(
        Panel(
            f"[bold white]{final_texts['panel_title']}[/bold white]",
            box=box.DOUBLE_EDGE,
            expand=False,
        )
    )
    console.print()

    health = state.get_health_score()
    label = state.get_health_label()
    health_color = get_health_color(health)

    console.print(f"  [bold]{final_texts['events_completed_label']}:[/bold] {events_completed}")
    console.print(f"  [bold]{final_texts['month_label']}:[/bold] {final_texts['month_label']} {state.month}")
    console.print()
    console.print(
        Panel(
            f"[bold {health_color}]{health}/100 - {label}[/bold {health_color}]",
            title=f"[bold]{final_texts['health_panel_title']}[/bold]",
            border_style=health_color,
            expand=False,
        )
    )
    console.print()

    table = Table(box=box.SIMPLE, show_header=True, expand=False)
    table.add_column(texts["outcome"]["table_headers"]["variable"], style="bold")
    table.add_column("Final", justify="right")

    var_keys = get_all_variable_keys()
    
    for key in var_keys:
        name = get_variable_name(key)
        value = getattr(state, key)
        display_max = get_variable_display_max(key)
        color_logic = get_config()["variables"][key]["color_logic"]
        color = get_value_color(value, color_logic)
        
        display_value = str(value)
        if value > display_max:
            display_value = f"{value} (MAX)"
        
        table.add_row(name, f"[{color}]{display_value}[/{color}]")

    console.print(table)
    console.print()

    console.print(f"  [bold]{final_texts['reflection_title']}:[/bold]")
    console.print()
    for line in final_texts["reflection_lines"]:
        if line:
            console.print(f"  [dim]{line}[/dim]")
        else:
            console.print()
        time.sleep(0.2)
    
    console.print()
    console.print(f"  [bold italic cyan]{final_texts['final_message']}[/bold italic cyan]")
    console.print()
    console.print(f"  [bold green]{final_texts['thanks']}[/bold green]")
    console.print()
