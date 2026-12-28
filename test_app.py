"""Browser smoke tests. Run with Python and Playwright."""
from pathlib import Path
from os import getenv
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=getenv("CHROMIUM_PATH"))
    for width in [390, 1280]:
        p = browser.new_page(viewport={"width": width, "height": 844})
        errors = []
        p.on("pageerror", lambda error: errors.append(str(error)))
        p.goto(Path(__file__).with_name("index.html").as_uri())

        def module(n):
            p.locator("nav button").nth(n).click()
            assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")

        def result():
            return p.inner_text("output")

        module(0)
        assert p.locator(".entry").count() == 47
        p.fill("#query", "ATA 34")
        assert p.inner_text(".code") == "34"
        module(1)
        p.fill("#query", "dfdr")
        assert "Flight Data" in p.inner_text(".entry")
        module(2)
        assert "304,8" in result()
        p.select_option("#kind", "Basınç")
        p.fill("#value", "1")
        assert "0,068947" in result()
        p.select_option("#kind", "Sıcaklık")
        p.fill("#value", "0")
        assert "32 °F" in result()
        p.click("#swap")
        p.fill("#value", "32")
        assert "0 °C" in result()
        module(3)
        for i, (a, b) in enumerate([(28,2),(28,14),(28,56),(2,14),(2,56),(14,56)]):
            p.select_option("#pair", index=i)
            p.fill("#a", str(a))
            p.fill("#b", str(b))
            assert [s.split(" = ")[1] for s in result().splitlines()] == ["28","2","14","56"]
        p.fill("#b", "0")
        assert "pozitif" in result()
        module(4)
        assert "0,325" in result()
        module(5)
        p.locator("textarea").nth(1).fill("Display blank.")
        assert result() == "DEFECT OBSERVED\nDisplay blank."
        for i in (6, 7):
            module(i)
            p.fill("#title", "DEMO-123")
            p.fill("#body", "<b>training</b>")
            p.click(".primary")
            p.reload()
            module(i)
            assert p.inner_text(".entry p") == "<b>training</b>"
            p.click(".entry button")
            p.fill("#title", "Updated")
            p.click(".primary")
            assert "Updated" in p.inner_text(".entry")
            with p.expect_download() as download:
                p.click("#export")
            assert "Updated" in download.value.path().read_text()
            p.once("dialog", lambda d: d.accept())
            p.click(".danger")
            assert "Henüz" in p.inner_text(".list")
        assert not errors, errors
        print(width, "OK")
        p.close()
    browser.close()
