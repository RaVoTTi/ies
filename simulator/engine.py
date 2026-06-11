from typing import List, Tuple, Dict
from state import GameState
from events import Event, EventOption
from config import get_variable_name


def process_event(
    state: GameState, event: Event, option_id: str
) -> Tuple[GameState, EventOption]:
    selected_option = None
    for option in event.options:
        if option.id == option_id:
            selected_option = option
            break

    if selected_option is None:
        raise ValueError(f"Option {option_id} not found in event {event.id}")

    new_state = state.apply_effects(selected_option.effects)
    return new_state, selected_option


def get_variable_changes(effects: Dict[str, int]) -> List[Tuple[str, int, int]]:
    changes = []
    for key, delta in effects.items():
        if delta != 0:
            name = get_variable_name(key)
            changes.append((name, delta, delta))
    return changes
