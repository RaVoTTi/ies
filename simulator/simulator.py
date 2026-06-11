#!/usr/bin/env python3
import typer
from typing import Optional

from state import GameState
from events import load_events
from engine import process_event
from ai_advisor import AIAdvisor
from config import get_event_cycle_info
import ui


app = typer.Typer()


@app.command()
def run(business: Optional[str] = typer.Option("Empresa de Suministros Mineros", "--business", "-b", help="Nombre del negocio")):
    state = GameState()
    events = load_events()
    advisor = AIAdvisor()
    
    total_events = len(events)
    current_phase = 0

    ui.show_intro(business)

    for i, event in enumerate(events, 1):
        if event.phase != current_phase:
            current_phase = event.phase
            ui.show_phase_intro(current_phase)

        cycle_info = ui.get_event_cycle_info(event.cycle)
        
        state_before = state.model_copy()

        if cycle_info.get("shows_state", True):
            ui.clear_screen()
            ui.show_state(state)
            print()
        
        ui.show_event(event, i, total_events)

        option_id = ui.show_options(event)
        state, selected_option = process_event(state, event, option_id)
        
        if selected_option.sets_flag:
            state.add_flag(selected_option.sets_flag)

        ui.show_outcome(state_before, state, event, selected_option)

        if cycle_info.get("shows_ai", True) and event.ai_mode:
            ui.show_ai_moment(event)

        if cycle_info.get("shows_lesson", True):
            ui.show_reflection(event)

    ui.show_final(state, total_events)


if __name__ == "__main__":
    app()
