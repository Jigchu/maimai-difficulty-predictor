import re
from pathlib import Path

from misc.data import chart_list, data_directory
from misc.simai_data import SimaiData


def parse():
    parsed_charts_dir = data_directory / "parsed_charts"
    if not parsed_charts_dir.exists():
        parsed_charts_dir.mkdir()

    chart_filepaths = chart_list.read_text().split("\n")
    for fp in chart_filepaths:
        file = Path(fp)
        if not file.exists():
            raise FileNotFoundError(f"Could not parse {file.name}!")

        raw_json = file.read_text()
        simai_data = SimaiData.model_validate_json(raw_json)
        parsed_chart = parse_chart(simai_data.chart)
        simai_data.chart = parsed_chart
        parsed_chart_file = parsed_charts_dir / simai_data.to_filename()
        parsed_chart_file.touch()
        _ = parsed_chart_file.write_text(simai_data.model_dump_json(), encoding="utf-8")


def parse_chart(chart: str) -> str:
    chart_sections: list[str] = []
    pattern = re.compile(r"\{(?P<divider>\d*)\}(?P<section>.*)\{)")
    for section in re.finditer(pattern, chart):
        length_divider = section.group("divider")
        chart_section = section.group("section").strip()
        if chart_section == "":
            continue

        parsed_section = parse_to_base(length_divider, chart_section)
        chart_sections.append(parsed_section)

    return ""


def parse_to_base(length_divider: str, chart_section: str) -> str:
    parsed_chart = ""
    notes = chart_section.split(sep=",")

    return f"{{{length_divider}}} {parsed_chart}"
