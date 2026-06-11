from typing import List, Optional
import random
from config import get_ai_insights, get_texts


class AIAdvisor:
    def __init__(self):
        self.available = self._check_availability()

    def _check_availability(self) -> bool:
        try:
            import urllib.request
            urllib.request.urlopen("https://api.openai.com", timeout=2)
            return True
        except:
            return False

    def get_questions(self, questions: List[str]) -> List[str]:
        return questions

    def get_ai_insight(self, context: str) -> Optional[str]:
        if not self.available:
            return None

        insights = get_ai_insights()
        return random.choice(insights)

    def format_questions_display(self, questions: List[str]) -> str:
        texts = get_texts()
        ai_texts = texts["ai_advisor"]
        
        lines = [f"[bold cyan]{ai_texts['title']}:[/bold cyan]", ""]
        lines.append(f'"{ai_texts["intro_quote"]}"')
        lines.append("")
        for i, q in enumerate(questions, 1):
            lines.append(f"  {i}. {q}")
        lines.append("")
        lines.append(f"[dim]{ai_texts['footer']}[/dim]")
        return "\n".join(lines)
