import json
from pathlib import Path
from typing import Dict, Any, Optional


DATA_DIR = Path(__file__).parent / "data"


def load_json(filename: str) -> Dict[str, Any]:
    filepath = DATA_DIR / filename
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


_config = None
_texts = None
_ai_insights = None


def get_config() -> Dict[str, Any]:
    global _config
    if _config is None:
        _config = load_json("config.json")
    return _config


def get_texts() -> Dict[str, Any]:
    global _texts
    if _texts is None:
        _texts = load_json("texts.json")
    return _texts


def get_ai_insights() -> list:
    global _ai_insights
    if _ai_insights is None:
        data = load_json("ai_insights.json")
        _ai_insights = data["insights"]
    return _ai_insights


def get_variable_name(key: str) -> str:
    config = get_config()
    return config["variables"].get(key, {}).get("name", key)


def get_variable_default(key: str) -> int:
    config = get_config()
    return config["variables"].get(key, {}).get("default", 0)


def get_variable_min(key: str) -> int:
    config = get_config()
    return config["variables"].get(key, {}).get("min", 0)


def get_variable_max(key: str) -> int:
    config = get_config()
    return config["variables"].get(key, {}).get("max", 150)


def get_variable_display_max(key: str) -> int:
    config = get_config()
    return config["variables"].get(key, {}).get("display_max", 100)


def get_all_variable_keys() -> list:
    config = get_config()
    return list(config["variables"].keys())


def get_category_name(category: str) -> str:
    config = get_config()
    return config["categories"].get(category, {}).get("name", category.upper())


def get_category_color(category: str) -> str:
    config = get_config()
    return config["categories"].get(category, {}).get("color", "white")


def get_category_icon(category: str) -> str:
    config = get_config()
    return config["categories"].get(category, {}).get("icon", "")


def get_health_label(score: int) -> str:
    config = get_config()
    thresholds = config["health"]["thresholds"]
    labels = config["health"]["labels"]
    
    if score >= thresholds["expansion"]:
        return labels["expansion"]
    elif score >= thresholds["stable"]:
        return labels["stable"]
    elif score >= thresholds["tension"]:
        return labels["tension"]
    elif score >= thresholds["operational_risk"]:
        return labels["operational_risk"]
    else:
        return labels["crisis"]


def get_value_color(value: int, color_logic: str) -> str:
    config = get_config()
    thresholds = config["value_thresholds"][color_logic]
    colors = config["value_colors"][color_logic]
    
    if color_logic == "positive":
        if value > thresholds["good"]:
            return colors["good"]
        elif value > thresholds["warning"]:
            return colors["warning"]
        else:
            return colors["bad"]
    else:
        if value < thresholds["good"]:
            return colors["good"]
        elif value < thresholds["warning"]:
            return colors["warning"]
        else:
            return colors["bad"]


def get_health_color(score: int) -> str:
    config = get_config()
    thresholds = config["health"]["color_thresholds"]
    
    if score >= thresholds["good"]:
        return "green"
    elif score >= thresholds["warning"]:
        return "yellow"
    else:
        return "red"


def get_phase_info(phase: int) -> Dict[str, Any]:
    config = get_config()
    return config["phases"].get(str(phase), config["phases"]["1"])


def get_event_cycle_info(cycle: str) -> Dict[str, Any]:
    config = get_config()
    default_cycle = {
        "shows_state": True,
        "shows_ai": True,
        "shows_lesson": True
    }
    return config["event_cycles"].get(cycle, default_cycle)


def get_ai_mode_config(mode: str) -> Dict[str, Any]:
    config = get_config()
    return config["ai_modes"].get(mode, config["ai_modes"]["diagnostic"])


def get_animation_config() -> Dict[str, float]:
    texts = get_texts()
    return texts.get("animations", {"typing_speed": 0.03, "reveal_delay": 0.5, "impact_pause": 1.0})
