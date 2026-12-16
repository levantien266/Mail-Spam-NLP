"""Mở bản ngoại tuyến. Cũng hỗ trợ python -m streamlit run app.py."""
from pathlib import Path
import sys
import webbrowser

ROOT = Path(__file__).resolve().parent
DEFAULT = ROOT / "MailScope.html"
TRAINED_DIR = ROOT / "results" / "final"
RETRAINED = TRAINED_DIR / "MailScope.html"


def trained_available():
    return all((TRAINED_DIR / name).is_file()
               for name in ("models.json", "validation.csv", "summary.json"))


def main():
    if "streamlit" in sys.modules:
        import streamlit as st
        import streamlit.components.v1 as components
        from build_web import render

        st.set_page_config(page_title="MailScope", page_icon="✉", layout="wide")
        offer_choice = trained_available()
        st.html("""
            <style>
            .stMainBlockContainer {max-width:100%; padding:0}
            header[data-testid=stHeader], .stAppDeployButton {display:none}
            .stMainBlockContainer > [data-testid=stVerticalBlock] {gap:0;height:100dvh}
            .stMainBlockContainer [data-testid=stElementContainer]:has(>iframe) {
                flex:1 1 0; min-height:0; height:auto;
            }
            .stMainBlockContainer [data-testid=stElementContainer]:has([data-testid=stCheckbox]) {
                background:white; width:100%;
            }
            .stMainBlockContainer [data-testid=stCheckbox] {padding:10px 4vw;background:#fff}
            .stMainBlockContainer iframe {height:100%; display:block}
            </style>
        """)
        own = offer_choice and st.toggle("Bản huấn luyện lại / Retrained")
        try:
            # Luôn dùng giao diện mới kể cả khi results/final chứa HTML của phiên bản trước.
            html = render(TRAINED_DIR) if own else DEFAULT.read_text(encoding="utf-8")
        except (OSError, ValueError, KeyError) as exc:
            st.error(f"Không đọc được mô hình đã chọn. Kiểm tra bộ kết quả. ({exc})")
            st.stop()
        components.html(html, height=900, scrolling=True)
    else:
        page = RETRAINED if "--trained" in sys.argv else DEFAULT
        if not page.exists():
            raise SystemExit("Run python train.py --final first or open MailScope.html.")
        print(page)
        webbrowser.open(page.as_uri())


if __name__ == "__main__":
    main()
