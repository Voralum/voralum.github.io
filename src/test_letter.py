"""Run from the root after build.py. The intercepted site never opens a mail app."""
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import sync_playwright


class Letter(unittest.TestCase):
    def test_edit(self):
        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            page = browser.new_page(reduced_motion="reduce")
            def serve(route):
                path = urlsplit(route.request.url).path
                if path in ("/index.html", "/en/index.html", "/assets/site.js", "/assets/site.css"):
                    route.fulfill(path=Path(path[1:]))
                else:
                    route.abort()
            page.route("**/*", serve)
            for path in ("index.html", "en/index.html"):
                with self.subTest(path=path):
                    page.goto("http://website.test/" + path)
                    tool = page.locator(".tool")
                    for preset in tool.locator("[data-pre]").all():
                        preset.click()
                        v, m, people = map(int, preset.get_attribute("data-pre").split(","))
                        hours = v * m * people / 60
                        self.assertEqual(preset.get_attribute("aria-pressed"), "true")
                        active = "over" if hours > 40 else "on"
                        self.assertEqual(tool.locator(".week i." + active).count(), min(40, int(hours + .5)))
                    changes = tool.evaluate("""t => {
                        const observer = new MutationObserver(() => {});
                        observer.observe(t, {attributes:true, childList:true, subtree:true});
                        t.querySelector('[data-r]').dispatchEvent(new Event('input', {bubbles:true}));
                        return observer.takeRecords().length;
                    }""")
                    self.assertEqual(changes, 0)
                    letter = page.locator(".desk textarea")
                    chip = page.locator(".desk .chips button").first
                    line = "- " + chip.text_content() + "\n"
                    original = "Equipo de diseño\n" + letter.input_value()
                    letter.fill(original)
                    chip.click()
                    end = page.locator(".desk").get_attribute("data-end")
                    expected = original.removesuffix(end) + line + end
                    self.assertEqual(letter.input_value(), expected)
                    href = page.locator("[data-write]").get_attribute("href")
                    self.assertEqual(parse_qs(urlsplit(href).query)["body"], [expected.replace("\n", "\r\n")])
                    letter.fill(original)
                    self.assertEqual(chip.get_attribute("aria-pressed"), "false")
                    chip.click()
                    chip.click()
                    self.assertEqual(letter.input_value(), original)
                    for custom in ("", "Mi diseño", "Mi diseño\n", "- A Coruña", "Saludo\n- Otra idea\n"):
                        with self.subTest(custom=custom):
                            letter.fill(custom)
                            chip.click()
                            self.assertIn(line.rstrip(), letter.input_value().splitlines())
                            chip.click()
                            self.assertEqual(letter.input_value(), custom)
            browser.close()


if __name__ == "__main__":
    unittest.main()
