"""Shared look and feel for the Student Stress Check app.

Design tokens (colours, radii, type scale) follow the app_redesigned_code.html design.
All pages call inject_css() once, through the router in app.py.
"""
import html

import streamlit as st

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=block');

:root {
  --primary: #254E3B; --on-primary: #FFFFFF; --primary-container: #3D6652;
  --on-primary-container: #B5E2C9; --secondary: #97472E; --secondary-container: #FFDBD0;
  --on-secondary-container: #772F18; --tertiary-container: #CCE5FF; --on-tertiary-container: #0C334D;
  --surface: #F4FBF6; --surface-lowest: #FFFFFF; --surface-low: #EFF5F0; --surface-container: #E9F0EA;
  --surface-high: #E3EAE5; --surface-highest: #DDE4DF; --on-surface: #161D1A;
  --on-surface-variant: #414944; --outline-variant: #C1C8C2;
}

html, body, .stApp, [data-testid="stAppViewContainer"] { font-family: 'Inter', sans-serif; }
.stApp :where(p, h1, h2, h3, h4, h5, h6, li, label, span, div, a, button, input, textarea, summary):not(.material-symbols-outlined):not([data-testid="stIconMaterial"]) {
  font-family: 'Inter', sans-serif;
}
.material-symbols-outlined {
  font-family: 'Material Symbols Outlined'; font-weight: normal; font-style: normal;
  font-size: 20px; line-height: 1; display: inline-block; white-space: nowrap;
  direction: ltr; vertical-align: middle; font-feature-settings: 'liga'; -webkit-font-smoothing: antialiased;
}

/* Page frame */
[data-testid="stMainBlockContainer"], .block-container { max-width: 56rem; padding-top: 2.5rem; padding-bottom: 4rem; }
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] { background: var(--surface-low); }

/* Sidebar navigation: rounded pills */
[data-testid="stSidebarNavLink"] { border-radius: 9999px; padding: 8px 16px; font-weight: 500; }
[data-testid="stSidebarNavLink"][aria-current="page"] { background: var(--primary); }
[data-testid="stSidebarNavLink"][aria-current="page"], [data-testid="stSidebarNavLink"][aria-current="page"] * { color: var(--on-primary) !important; }

/* Type scale */
.ssc-h1 { font-size: 36px; line-height: 44px; letter-spacing: -0.75px; font-weight: 700; color: var(--on-surface); margin: 0 0 8px 0; }
.ssc-lead { font-size: 16px; line-height: 26px; color: var(--on-surface-variant); max-width: 65ch; margin: 0; }
.ssc-title { font-size: 16px; line-height: 24px; font-weight: 600; letter-spacing: -0.1px; color: var(--on-surface); margin: 0; }
.ssc-sub { font-size: 14px; line-height: 22px; color: var(--on-surface-variant); margin: 0; }
.ssc-label-sm { font-size: 12px; line-height: 16px; font-weight: 500; letter-spacing: .2px; color: var(--on-surface-variant); }
.ssc-headline-md { font-size: 18px; line-height: 26px; font-weight: 600; letter-spacing: -0.2px; color: var(--on-surface); margin: 0; }
.ssc-headline-lg { font-size: 24px; line-height: 32px; font-weight: 600; letter-spacing: -0.4px; color: var(--on-surface); margin: 0; }
.ssc-q { font-size: 16px; line-height: 26px; color: var(--on-surface); margin: 0 0 4px 0; }
@media (max-width: 640px) { .ssc-h1 { font-size: 28px; line-height: 34px; letter-spacing: -0.5px; } }

/* Notice */
.ssc-notice { display: flex; gap: 8px; align-items: flex-start; background: var(--surface-container); border-radius: 16px; padding: 16px; margin-top: 16px; }
.ssc-notice .material-symbols-outlined { color: var(--primary); margin-top: 2px; }
.ssc-notice p { margin: 0; font-size: 14px; line-height: 22px; color: var(--on-surface-variant); }

/* Cards (containers with a key starting with card_) */
[class*="st-key-card_"] { background: var(--surface-lowest); border-radius: 20px; padding: 24px; box-shadow: 0 2px 12px rgba(22,29,26,0.04); gap: 1rem; }
.ssc-card-head { display: flex; align-items: center; gap: 8px; }
.ssc-icon-circle { display: inline-flex; align-items: center; justify-content: center; width: 40px; height: 40px; border-radius: 9999px; background: var(--surface-container); color: var(--primary); }
.ssc-sep { border: 0; border-top: 1px solid var(--surface-container); margin: 8px 0 4px 0; }

/* Preset bar buttons: neutral pills; the active preset is solid green; Clear is plain text */
[class*="st-key-card_presets"] button { border-radius: 9999px; border: none; font-weight: 500; transition: background-color 120ms ease-out; }
[class*="st-key-card_presets"] button p { font-weight: 500; }
[class*="st-key-card_presets"] [data-testid="stBaseButton-secondary"] { background: var(--surface-container); color: var(--on-surface-variant); }
[class*="st-key-card_presets"] [data-testid="stBaseButton-secondary"]:hover { background: var(--surface-high); color: var(--on-surface); }
[class*="st-key-card_presets"] [data-testid="stBaseButton-primary"] { background: var(--primary) !important; color: var(--on-primary) !important; }
[class*="st-key-card_presets"] [data-testid="stBaseButton-primary"] p { color: var(--on-primary) !important; }
[class*="st-key-card_presets"] [data-testid="stBaseButton-primary"]:hover { background: var(--primary-container) !important; }
[class*="st-key-card_presets"] [data-testid="stBaseButton-tertiary"] { background: transparent; color: var(--on-surface-variant); }
[class*="st-key-card_presets"] [data-testid="stBaseButton-tertiary"]:hover { background: var(--surface-container); color: var(--on-surface); }

/* Answer pills: unselected = soft grey-green, selected = solid green with white text */
[data-testid="stBaseButton-pills"], button[kind="pills"] { border-radius: 9999px; background: var(--surface-container); color: var(--on-surface-variant); border: none; padding: 4px 16px; font-size: 14px; font-weight: 500; transition: background-color 120ms ease-out; }
[data-testid="stBaseButton-pills"]:hover, button[kind="pills"]:hover { background: var(--surface-high); color: var(--on-surface); }
[data-testid="stBaseButton-pillsActive"], button[kind="pillsActive"] { border-radius: 9999px; background: var(--primary) !important; color: var(--on-primary) !important; border: none !important; padding: 4px 16px; font-size: 14px; font-weight: 500; }
[data-testid="stBaseButton-pillsActive"]:hover, button[kind="pillsActive"]:hover { background: var(--primary-container) !important; }
[data-testid="stBaseButton-pillsActive"] p, [data-testid="stBaseButton-pillsActive"] span, button[kind="pillsActive"] p, button[kind="pillsActive"] span { color: var(--on-primary) !important; }

/* Progress */
.ssc-progress-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
.ssc-progress-count { font-size: 14px; font-weight: 500; color: var(--primary); font-variant-numeric: tabular-nums; }
.ssc-track { width: 100%; height: 10px; border-radius: 9999px; background: var(--surface-container); overflow: hidden; }
.ssc-fill { height: 100%; border-radius: 9999px; background: var(--primary); transition: width 220ms cubic-bezier(0.2,0,0,1); }

/* Results */
[class*="st-key-card_results"] { padding: 32px; gap: 1.5rem; }
.ssc-eyebrow { font-size: 12px; font-weight: 500; letter-spacing: .08em; text-transform: uppercase; color: var(--on-surface-variant); }
.ssc-chip { display: inline-flex; align-items: center; gap: 4px; border-radius: 9999px; padding: 4px 16px; font-size: 12px; font-weight: 500; font-variant-numeric: tabular-nums; }
.ssc-top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 8px; }
.ssc-bars { background: var(--surface-low); border-radius: 16px; padding: 24px; display: flex; flex-direction: column; gap: 16px; }
.ssc-row { display: grid; grid-template-columns: 1fr; gap: 8px; align-items: center; }
@media (min-width: 640px) { .ssc-row { grid-template-columns: 4fr 7fr 1fr; } }
.ssc-row-name { font-size: 14px; line-height: 20px; font-weight: 500; color: var(--on-surface); margin: 0; }
.ssc-row-pct { font-size: 12px; line-height: 16px; font-weight: 500; color: var(--on-surface-variant); margin: 0; font-variant-numeric: tabular-nums; }
.ssc-row-pct.stand { color: var(--secondary); }
.ssc-bar { position: relative; height: 12px; border-radius: 9999px; background: var(--surface-highest); }
.ssc-bar-fill { height: 100%; border-radius: 9999px; background: var(--primary); }
.ssc-bar-fill.stand { background: var(--secondary); }
.ssc-avg { position: absolute; top: -4px; height: 20px; width: 2px; background: var(--on-surface); }
.ssc-val { text-align: right; font-size: 14px; font-weight: 500; color: var(--on-surface); font-variant-numeric: tabular-nums; }
.ssc-legend { display: flex; align-items: center; gap: 16px; font-size: 12px; font-weight: 500; color: var(--on-surface-variant); }
.ssc-legend span.item { display: inline-flex; align-items: center; gap: 4px; }
.ssc-swatch { width: 12px; height: 12px; border-radius: 4px; background: var(--primary); display: inline-block; }
.ssc-tick { width: 2px; height: 14px; background: var(--on-surface); display: inline-block; }
.ssc-next { background: var(--surface-container); border-radius: 16px; padding: 24px; }
.ssc-next ul { margin: 8px 0 0 0; padding-left: 24px; font-size: 14px; line-height: 22px; color: var(--on-surface-variant); }
.ssc-next li { margin-bottom: 4px; }
.ssc-sidebar-note { background: var(--surface-container); border-radius: 16px; padding: 16px; margin-top: 24px; }
.ssc-sidebar-note p { margin: 0; font-size: 14px; line-height: 22px; color: var(--on-surface-variant); }
.ssc-sidebar-note .head { display: flex; align-items: center; gap: 4px; color: var(--primary); font-size: 12px; font-weight: 500; margin-bottom: 4px; }
.ssc-sidebar-note .head .material-symbols-outlined { font-size: 16px; }
"""


def inject_css() -> None:
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)


def icon(name: str, size: int = 20) -> str:
    return f'<span class="material-symbols-outlined" style="font-size:{size}px" aria-hidden="true">{name}</span>'


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def sidebar_note(n_respondents: int) -> None:
    st.markdown(
        '<div class="ssc-sidebar-note"><div class="head">' + icon("lock", 16) + "<span>Private by design</span></div>"
        f"<p>Compared against {n_respondents} surveyed university students. "
        "Your answers are not stored.</p></div>",
        unsafe_allow_html=True,
    )
