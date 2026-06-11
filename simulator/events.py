import json
from pathlib import Path
from pydantic import BaseModel
from typing import List, Dict, Optional


class DatasetVariable(BaseModel):
    name: str
    status: str


class EventOption(BaseModel):
    id: str
    text: str
    effects: Dict[str, int]
    outcome: str
    sets_flag: Optional[str] = None


class Event(BaseModel):
    id: str
    phase: int
    cycle: str
    category: str
    title: str
    description: str
    ai_mode: str
    reflection_question: str
    options: List[EventOption]
    ai_questions: Optional[List[str]] = None
    ai_risk_message: Optional[str] = None
    ai_blind_message: Optional[str] = None
    dataset_variables: Optional[List[DatasetVariable]] = None
    time_pressure: Optional[bool] = None


def load_events() -> List[Event]:
    data_path = Path(__file__).parent / "data" / "events.json"
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [Event(**e) for e in data["events"]]


def get_event_by_id(events: List[Event], event_id: str) -> Optional[Event]:
    for event in events:
        if event.id == event_id:
            return event
    return None
