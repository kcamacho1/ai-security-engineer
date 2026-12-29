from pathlib import Path
from playwright.sync_api import sync_playwright
import os, shutil
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    binary=os.environ.get("CHROMIUM_PATH") or shutil.which("chromium") or shutil.which("google-chrome")
    browser=p.chromium.launch(executable_path=binary,headless=True,args=["--no-sandbox"])
    page=browser.new_page(viewport={"width":1440,"height":1000},accept_downloads=True)
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.goto((root/"index.html").as_uri())
    assert page.locator("h1").inner_text()=="Your AI security dashboard"
    page.screenshot(path="/tmp/academy-desktop.png",full_page=True)
    page.get_by_role("button",name="Continue studying").click()
    assert page.locator("#lesson-1").get_attribute("open") is not None
    for field in ("training","lab","check"):
        page.locator(f'[data-lesson="1"][data-task="{field}"]').check()
    assert "Complete" in page.locator("#lesson-1 summary").inner_text()
    page.locator('[data-note="1"]').fill("Test evidence")
    page.get_by_role("button",name="Overview").click()
    assert "1/36" in page.locator("#overview").inner_text()
    page.get_by_role("button",name="Kanban board").click()
    assert page.locator('[data-drop-stage="done"] [data-card="lesson-1"]').count()==1
    page.locator('[data-board-stage="lesson-2"]').select_option("doing")
    assert page.locator('[data-drop-stage="doing"] [data-card="lesson-2"]').count()==1
    page.get_by_role("button",name="Study log").click()
    page.locator('[name="topic"]').fill("AI inventory lab")
    page.get_by_role("button",name="Save session").click()
    assert "AI inventory lab" in page.locator("#log").inner_text()
    page.get_by_role("button",name="Portfolio projects").click()
    page.locator('[data-score="1"]').fill("85")
    page.locator('[data-score="1"]').press("Tab")
    page.locator('[data-project="1"]').check()
    assert "Complete" in page.locator(".project-card").first.inner_text()
    page.get_by_role("button",name="Certifications").click()
    page.get_by_role("button",name="Select recommended path").click()
    assert "$418" in page.locator("#certs").inner_text()
    with page.expect_download() as download:
        page.get_by_role("button",name="Export progress").click()
    backup=download.value.path()
    assert backup.exists()
    page.reload()
    assert "1/36" in page.locator("#overview").inner_text()
    assert "1/9" in page.locator("#overview").inner_text()
    page.get_by_role("button",name="Curriculum").click()
    page.locator("#search").fill("inventory")
    assert page.locator(".lesson").count()>=1
    page.locator("#search").fill("not-a-lesson-xyz")
    assert "No matching lessons" in page.locator("#lessons").inner_text()
    page.get_by_role("button",name="Settings & backup").click()
    page.locator("#target").fill("30")
    page.locator("#target").press("Tab")
    assert "13.8 weeks" in page.locator("#settings").inner_text()
    page.set_viewport_size({"width":390,"height":844})
    page.get_by_role("button",name="Overview").click()
    page.screenshot(path="/tmp/academy-mobile.png",full_page=True)
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert not errors,errors
    browser.close()
print("PASS: lesson progress, notes, logs, project, certificate budget, export, reload, search, pacing, mobile width and JS errors")
