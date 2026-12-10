"""The List | Icons switch above the home page's results: readable in every colour theme."""

import pytest

from .conftest import axe_violations, page_shell

BODY = """
<div class="rd rd-results"><div class="rd-toolbar"><div class="rd-toolbar__right">
<div class="rd-viewswitch" id="rd-viewswitch" role="group" aria-label="How results are shown">
<button type="button" class="rd-btn" data-hitview="list" aria-pressed="true" title="List"><svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><path d="M8 6h13"/></svg><span class="rd-viewswitch__label">List</span></button>
<button type="button" class="rd-btn" data-hitview="icons" aria-pressed="false" title="Icons"><svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><rect x="3" y="3" width="7" height="7"/></svg><span class="rd-viewswitch__label">Icons</span></button>
</div></div></div></div>
"""


@pytest.mark.parametrize("colours", ["", "contrast", "dark", "sepia"])
def test_the_view_switch_has_enough_contrast_in_every_colour_theme(page, site, axe_js, colours):
	attr = f' data-rd-colours="{colours}"' if colours else ""
	html = page_shell(BODY).replace('<html lang="en">', f'<html lang="en"{attr}>')
	page.goto(site.write(f"hitview-{colours or 'plain'}.html", html), wait_until="domcontentloaded")
	assert [v for v in axe_violations(page, axe_js) if v[0] == "color-contrast"] == []
