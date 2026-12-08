from pathlib import Path

from pydantic import BaseModel


class SimaiData(BaseModel):
    chart_name: str = ""
    chart_difficulty: str = ""
    chart_level: float = 0
    chart: str = ""

    def to_filename(self):
        chart_name = (self.chart_name,)
        difficulty = self.chart_difficulty
        level = self.chart_level

        return f"{chart_name}_{difficulty}_{level}.txt"


def pull_simai_data(chart_file: Path) -> SimaiData:
    if not chart_file.exists():
        raise FileNotFoundError(f"Could not pull data from {chart_file.name}!")

    raw_chart = chart_file.read_text(encoding="utf-8")
    simai_data = SimaiData.model_validate_json(raw_chart)

    return simai_data
