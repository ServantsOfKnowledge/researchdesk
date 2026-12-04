"""Easy reading (easyreader.js): one page of text at a time, the reader's own settings, their place kept."""

from .conftest import axe_violations, page_shell

PAGES = [
	"The first page.\n\nA second paragraph, wrapped\nover two printed lines.",
	"Printed line one of a paragraph that runs\nlong across the page and goes on\nuntil it ends here.\n"
	"A new paragraph starts and runs on for a\nwhole line of the page and then\nends short.\nAnd one more.",
	"Third page.",
]
BODY = """
<div id="rd-item" data-item="b1">
<a class="rd-btn" id="rd-continue" href="#rd-reader" hidden></a>
<div id="rd-reader">
<button class="rd-view" data-view="easy" type="button">Easy reading</button>
<div class="rd-view-pane rd-easy" data-pane="easy" id="rd-easy" data-start="0">
 <div class="rd-easy__bar"><button class="rd-btn" data-easy="settings" aria-expanded="false" aria-controls="rd-easy-settings" type="button">Text and colours</button>
 <span id="rd-easy-where" role="status"></span><button class="rd-btn" data-easy="full" type="button">Full screen</button></div>
 <div class="rd-easy__panel" id="rd-easy-settings" hidden>
  <button class="rd-btn" type="button" data-pref="size" data-value="0.1" aria-label="Larger text">A+</button>
  <button class="rd-btn" type="button" data-pref="theme" data-value="dark" aria-pressed="false">Dark</button></div>
 <article class="rd-easy__page" id="rd-easy-page" tabindex="0" aria-label="Page text"></article>
 <div class="rd-easy__foot"><button class="rd-btn" id="rd-easy-prev" data-easy-step="-1" type="button">Previous</button>
 <input type="range" id="rd-easy-range" min="1" max="1" value="1" aria-label="Page">
 <button class="rd-btn" id="rd-easy-next" data-easy-step="1" type="button">Next</button></div>
</div></div></div>
<script>window.RD_I18N = { messages: {} };
const PAGES = %s;
window.fetch = (url) => {
  const leaf = Number(new URL(url, location.href).searchParams.get("leaf"));
  return Promise.resolve({ json: () => Promise.resolve({ message:
    { leaf, last: PAGES.length - 1, label: String(leaf + 1), text: PAGES[leaf], has_text: true } }) });
};</script>
<script src="/assets/sok_resdesk/js/a11y.js"></script>
<script src="/assets/sok_resdesk/js/easyreader.js"></script>
"""


def _open(page, site, saved=None):
	import json

	prefix = f"localStorage.setItem('rd:pos:b1', JSON.stringify({saved}));" if saved else ""
	page.add_init_script(prefix)
	page.goto(site.write("easy.html", page_shell(BODY % json.dumps(PAGES))), wait_until="domcontentloaded")
	page.evaluate("document.getElementById('rd-easy').classList.remove('is-hidden')")
	page.click(".rd-view")  # opens the view, as the tab would
	page.wait_for_selector("#rd-easy-page p")


def test_a_page_is_shown_as_paragraphs_and_turned_with_the_buttons_and_arrows(page, site):
	_open(page, site)
	assert (
		page.locator("#rd-easy-page p").count() == 2
	)  # a blank line ends a paragraph, a line break does not
	assert "wrapped over two printed lines" in page.inner_text("#rd-easy-page")
	assert page.inner_text("#rd-easy-where") == "Page 1 of 3"
	assert page.is_disabled("#rd-easy-prev")
	page.click("#rd-easy-next")
	page.wait_for_function("document.getElementById('rd-easy-where').textContent.includes('Page 2')")
	assert page.locator("#rd-easy-page p").count() == 3  # a short sentence-end line ends a paragraph too
	page.keyboard.press("ArrowRight")
	page.wait_for_function("document.getElementById('rd-easy-where').textContent.includes('Page 3')")
	assert page.is_disabled("#rd-easy-next")
	page.keyboard.press("ArrowLeft")
	page.wait_for_function("document.getElementById('rd-easy-where').textContent.includes('Page 2')")


def test_size_and_theme_are_kept_for_next_time(page, site):
	_open(page, site)
	page.click('[data-easy="settings"]')
	assert page.is_visible("#rd-easy-settings")
	assert page.get_attribute('[data-easy="settings"]', "aria-expanded") == "true"
	page.click('[data-pref="size"]')
	page.click('[data-pref="theme"]')
	assert page.get_attribute("#rd-easy", "data-theme") == "dark"
	assert page.get_attribute('[data-pref="theme"]', "aria-pressed") == "true"
	assert (
		page.evaluate("document.getElementById('rd-easy').style.getPropertyValue('--easy-size')") == "1.3rem"
	)
	kept = page.evaluate("JSON.parse(localStorage.getItem('rd:easy'))")
	assert (kept["theme"], kept["size"]) == ("dark", 1.3)
	page.reload()
	assert page.get_attribute("#rd-easy", "data-theme") == "dark"


def test_the_place_is_remembered_and_continue_reading_offers_it(page, site, axe_js):
	_open(page, site)
	page.click("#rd-easy-next")
	page.wait_for_function("document.getElementById('rd-easy-where').textContent.includes('Page 2')")
	assert page.evaluate("JSON.parse(localStorage.getItem('rd:pos:b1')).leaf") == 1
	page.reload()
	assert page.is_visible("#rd-continue")
	assert page.inner_text("#rd-continue") == "Continue reading (page 2)"
	assert axe_violations(page, axe_js) == []
