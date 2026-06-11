from pydantic import BaseModel, Field
from typing import Dict, List, Optional
from config import (
    get_variable_name,
    get_variable_default,
    get_variable_min,
    get_variable_max,
    get_all_variable_keys,
    get_health_label,
)


class GameState(BaseModel):
    cash: int = Field(default_factory=lambda: get_variable_default("cash"))
    inventory: int = Field(default_factory=lambda: get_variable_default("inventory"))
    customers: int = Field(default_factory=lambda: get_variable_default("customers"))
    satisfaction: int = Field(default_factory=lambda: get_variable_default("satisfaction"))
    risk: int = Field(default_factory=lambda: get_variable_default("risk"))
    month: int = Field(default=1, ge=1, le=12)
    flags: List[str] = Field(default_factory=list)
    history: List[str] = Field(default_factory=list)

    def get_variables(self) -> Dict[str, int]:
        result = {}
        for key in get_all_variable_keys():
            name = get_variable_name(key)
            result[name] = getattr(self, key)
        return result

    def apply_effects(self, effects: Dict[str, int]) -> "GameState":
        new_state = self.model_copy()
        new_state.flags = list(self.flags)
        new_state.history = list(self.history)
        for key, delta in effects.items():
            current = getattr(new_state, key)
            min_val = get_variable_min(key)
            max_val = get_variable_max(key)
            new_value = max(min_val, min(max_val, current + delta))
            setattr(new_state, key, new_value)
        new_state.month = min(12, self.month + 1)
        return new_state

    def add_flag(self, flag: str):
        if flag not in self.flags:
            self.flags.append(flag)

    def has_flag(self, flag: str) -> bool:
        return flag in self.flags

    def add_history(self, entry: str):
        self.history.append(entry)

    def get_health_score(self) -> int:
        positive_vars = ["cash", "inventory", "customers", "satisfaction"]
        positive_sum = sum(getattr(self, k) for k in positive_vars)
        positive = positive_sum / len(positive_vars)
        risk_penalty = self.risk * 0.5
        score = positive - risk_penalty
        return max(0, min(100, int(score)))

    def get_health_label(self) -> str:
        return get_health_label(self.get_health_score())
