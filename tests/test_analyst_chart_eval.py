"""Analyst chart eval: the gallery draws with the drawer's own renderer, cut from dashboard/index.html."""
from pathlib import Path

import pytest

from evaluation.analyst_charts.__main__ import END, START, chart_block, gallery_html

INDEX = Path(__file__).resolve().parents[1] / "dashboard" / "index.html"


def test_chart_block_is_the_drawers_renderer():
    block = chart_block(INDEX.read_text())
    assert block.startswith(START) and block.endswith(END) and "function anChart(c)" in block


def test_chart_block_refuses_a_page_without_markers():
    with pytest.raises(ValueError, match="analyst-chart:start"):
        chart_block("<script>function anChart(c) {}</script>")


def test_gallery_embeds_answers_without_closing_its_script():
    page = gallery_html([{"question": "q", "error": "x</script><b>"}], "function anChart(c) { return ''; }")
    assert "function anChart(c)" in page and page.count("</script>") == 1 and "x<\\/script>" in page
