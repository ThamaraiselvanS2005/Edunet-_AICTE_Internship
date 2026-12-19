"""Keyboard regressions for the offline dashboard. Optionally run axe-core."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

engine = os.getenv("BROWSER", "chromium")
axe = os.getenv("AXE_PATH")
with sync_playwright() as pw:
    browser = pw[engine].launch(executable_path=os.getenv("CHROME_PATH") if engine == "chromium" else None)
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
    page.evaluate("document.fonts.ready")
    key = page.keyboard.press
    el = page.locator
    violations = []
    if axe:
        page.add_script_tag(path=axe)

    def audit(state):
        if not axe:
            return
        hits = page.evaluate("""async () => (await axe.run(document, {
            runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}
        })).violations.map(v => [v.id, v.nodes.map(n => n.target.join(' ')).slice(0, 4)])""")
        print(state, hits, flush=True)
        violations.extend(hits)

    audit("Stations")
    el(".skip").focus()
    key("Enter")
    expect(el("#dashboard")).to_be_focused()
    key("Tab")
    expect(el("#explore")).to_be_focused()
    el("#openImport").press("Enter")
    audit("Import")
    key("Escape")
    expect(el("#openImport")).to_be_focused()
    el("#findPairs").press("Enter")
    expect(el("#searchSite")).to_be_focused()
    audit("Station finder")
    key("Escape")
    expect(el("#findPairs")).to_be_focused()
    el("#study").press("Enter")
    expect(el("#pairTitle")).to_be_focused()
    audit("Comparison")
    el("#gapChart").focus()
    months = el("#inspect option").evaluate_all("opts => opts.map(o => o.value)")
    assert len(months) == 147
    for action, index in [("Home", 0), ("ArrowLeft", 0), ("ArrowRight", 1),
                          ("End", -1), ("ArrowRight", -1), ("ArrowLeft", -2)]:
        key(action)
        expect(el("#inspect")).to_have_value(months[index])
        expect(el("#gapChart")).to_be_focused()
    el("#compare").press("Enter")
    audit("Model tests")
    el("#about").press("Enter")
    audit("Methods")
    el("#example").press("Enter")
    expect(el("#place")).to_be_focused()
    page.set_viewport_size({"width": 360, "height": 800})
    audit("Mobile comparison")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    browser.close()
    assert not violations, violations
    print(engine, "keyboard checks passed")
