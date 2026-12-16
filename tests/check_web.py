"""Kiểm thử tùy chọn với Playwright. Không cần Playwright khi mở app hay huấn luyện."""
import argparse
import csv
import io
import json
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from predict import predict  # noqa: E402


def run(page):
    errors, outbound = [], []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("request", lambda req: outbound.append(req.url) if req.url.startswith("http") else None)
    page.set_default_timeout(8000)
    page.goto((ROOT / "MailScope.html").as_uri())
    page.wait_for_function("phase === 'ready'")
    page.evaluate("document.fonts.ready")
    locator = page.locator
    click = page.click

    def verify_result():
        page.wait_for_selector(".verdict")
        item = page.evaluate("result")
        expected = predict(page.input_value("#subject"), page.input_value("#body"), page.input_value("#lang"))
        assert item["label"] == expected["label"] and item["lang"] == expected["lang"]
        assert abs(item["score"] - expected["score"]) < 1e-8

    def check_download(selector, count):
        with page.expect_download() as info:
            click(selector)
        rows = list(csv.DictReader(io.StringIO(info.value.path().read_text(encoding="utf-8-sig"))))
        assert len(rows) == count
        return rows

    assert page.input_value("#subject") == page.input_value("#body") == ""
    assert page.is_disabled("#analyze") and not locator(".verdict").count()
    page.fill("#body", "    ")
    assert page.is_disabled("#analyze")
    page.fill("#subject", "Họp nhóm hôm nay")
    page.fill("#body", "Các bạn nhớ mang máy tính để hoàn thiện báo cáo nhé.")
    page.select_option("#lang", "vi")
    draft = [page.input_value("#" + name) for name in ["subject", "body", "lang"]]
    click("#samples")
    page.keyboard.press("Escape")
    assert not page.is_visible("#sampleDialog")
    for sample in json.loads((ROOT / "web/samples.json").read_text(encoding="utf8")):
        click("#samples")
        click('[data-sample="' + sample['id'] + '"]')
        assert page.input_value("#body") == sample["body"]
        assert not locator(".verdict").count()
        click("#analyze")
        verify_result()
        assert page.evaluate("result.lang") == sample["lang"]
    click("#returnDraft")
    assert draft == [page.input_value("#" + name) for name in ["subject", "body", "lang"]]
    page.keyboard.press("Control+Enter")
    verify_result()
    click("#explain summary")
    assert page.is_visible("#details")
    click("[data-ui=en]")
    assert page.is_visible("#details") and page.input_value("#lang") == "vi"
    verify_result()
    page.select_option("#lang", "en")
    assert not locator(".verdict").count()
    click("#analyze")
    verify_result()
    page.fill("#body", "Bổ sung bài tập.")
    assert not locator(".verdict").count()
    click("#clear")
    assert not page.input_value("#body") and page.is_disabled("#analyze")
    click("#clear")
    assert page.input_value("#body") == "Bổ sung bài tập."
    click("#clear")
    page.fill("#body", "zzzmphhhffgq")
    click("#analyze")
    page.wait_for_function("phase === 'unknown'")
    assert not locator(".verdict").count()
    page.fill("#body", "Hẹn các bạn ở thư viện lúc 9 giờ sáng.")
    click("#analyze")
    verify_result()
    click("[data-ui=vi]")
    click(".nav [data-page=results]")
    for language in ["vi", "en"]:
        click(f"[data-bench={language}]")
        for source in ["test","external"]:
            click(f"[data-source={source}]")
            row = check_download("#exportTest", 1)[0]
            assert row["language"] == language and row["source"] == source
            assert abs(float(row["f1"]) - page.evaluate("report.evaluation[benchmark+'_'+source].all_rows.f1")) < 1e-10
        click("[data-view=cv]")
        assert not locator("[data-source]").count()
        assert locator(".detail tbody tr").count() == 36
        assert all(row['lang'] == language for row in check_download("#download", 36))
        click("[data-view=test]")
    click(".nav [data-page=data]")
    assert page.is_visible(".sources")
    click(".nav [data-page=check]")
    verify_result()

    # Kiểm tra tràn theo chiều ngang và nút bị cắt bằng cả hai bản dịch.
    for width in [320, 360, 390, 540, 768, 841, 1024, 1366]:
        page.set_viewport_size({"width": width, "height": 800})
        for lang in ("vi","en"):
            click(f"[data-ui={lang}]")
            for screen in ("check","results","cv","data"):
                if screen == "cv":
                    click("[data-view=cv]")
                else:
                    click(f".nav [data-page={screen}]")
                    if screen=="results":
                        click("[data-view=test]")
                layout = page.evaluate("""() => {
                  const cut=[...document.querySelectorAll('button,select,.stephead,.actions,.bench,.nav,.metrics')]
                    .filter(e=>e.offsetWidth && e.scrollWidth>e.clientWidth+2).map(e=>e.outerHTML.slice(0,80));
                  return [document.documentElement.scrollWidth - window.innerWidth,cut];
                }""")
                assert layout[0] <= 1 and not layout[1], (width, lang, screen, layout)
        print("Layout", width, "OK", flush=True)
    page.set_viewport_size({"width":390, "height":800})
    click(".nav [data-page=check]")
    click("#samples")
    click("[data-sample=prize]")
    click("#analyze")
    verify_result()
    assert locator(".verdict").bounding_box()['y'] < 600
    click("[data-edit=true]")
    assert page.evaluate("document.activeElement.id")=="body"
    assert not errors and not outbound, (errors,outbound)
    print("OK: 5 samples, manual language, edit, draft, undo, report tabs, 6 CSV exports, mobile, offline")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--chromium", help="Đường dẫn tới executable Chromium nếu dùng bản cài sẵn")
    options = parser.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, executable_path=options.chromium)
        try:
            run(browser.new_page(viewport={"width":1366, "height":820}, reduced_motion="reduce", accept_downloads=True))
        finally:
            browser.close()
