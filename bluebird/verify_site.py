"""Navigate the Bluebird site like a visitor and screenshot every page."""
import sys
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8453"
PAGES = [
    ("index.html", "accueil"),
    ("menu.html", "menu"),
    ("brunch.html", "brunch"),
    ("evenements.html", "evenements"),
    ("reservations.html", "reservations"),
    ("contact.html", "contact"),
    ("design-system.html", "design-system"),
]
OUT = "/home/xabier/Documents/Projets/frontend/bluebird/screenshots"

errors = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)

    # --- Click-through navigation: follow the actual header links ---
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.on("console", lambda m: errors.append(f"console[{m.type}] {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(f"pageerror {e}"))

    page.goto(f"{BASE}/index.html", wait_until="networkidle")
    for label, expected in [("Menu", "menu.html"), ("Brunch", "brunch.html"),
                            ("Événements", "evenements.html"), ("Contact", "contact.html"),
                            ("Accueil", "index.html")]:
        page.click(f".site-nav__list a:text-is('{label}')")
        page.wait_for_load_state("networkidle")
        if expected not in page.url:
            errors.append(f"nav '{label}' landed on {page.url}, expected {expected}")
    # CTA → réservations
    page.click(".site-nav__cta")
    page.wait_for_load_state("networkidle")
    if "reservations.html" not in page.url:
        errors.append(f"CTA landed on {page.url}")
    print("click-through navigation: OK" if not errors else f"nav issues: {errors}")

    def settle(pg):
        """Scroll through the page so lazy images and map tiles load."""
        pg.evaluate("document.querySelectorAll('.reveal').forEach(e => e.classList.add('is-visible'))")
        pg.evaluate("""async () => {
            for (let y = 0; y <= document.body.scrollHeight; y += 600) {
                window.scrollTo(0, y);
                await new Promise(r => setTimeout(r, 120));
            }
            window.scrollTo(0, 0);
        }""")
        try:
            pg.wait_for_load_state("networkidle", timeout=8000)
        except Exception:
            pass
        pg.wait_for_timeout(2500 if "contact" in pg.url else 500)

    # --- Desktop screenshots ---
    for path, name in PAGES:
        page.goto(f"{BASE}/{path}", wait_until="networkidle")
        page.wait_for_timeout(700)  # fonts + reveal animations
        settle(page)
        page.screenshot(path=f"{OUT}/desktop-{name}.png", full_page=True)
        print(f"desktop {name}: {page.title()}")
    page.close()

    # --- Mobile screenshots + nav toggle test ---
    mobile = browser.new_page(viewport={"width": 390, "height": 844},
                              user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)")
    mobile.goto(f"{BASE}/index.html", wait_until="networkidle")
    mobile.click(".nav-toggle")
    mobile.wait_for_timeout(250)
    if not mobile.locator(".site-nav__menu.is-open").count():
        errors.append("mobile nav did not open")
    mobile.screenshot(path=f"{OUT}/mobile-nav-open.png")
    mobile.click(".site-nav__list a:text-is('Brunch')")
    mobile.wait_for_load_state("networkidle")
    if "brunch.html" not in mobile.url:
        errors.append(f"mobile nav click landed on {mobile.url}")
    print("mobile nav toggle + click: OK")

    for path, name in PAGES:
        mobile.goto(f"{BASE}/{path}", wait_until="networkidle")
        mobile.wait_for_timeout(600)
        settle(mobile)
        mobile.screenshot(path=f"{OUT}/mobile-{name}.png", full_page=True)
        print(f"mobile {name}: ok")
    mobile.close()
    browser.close()

if errors:
    print("\nISSUES FOUND:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("\nAll pages navigated and screenshotted cleanly.")
