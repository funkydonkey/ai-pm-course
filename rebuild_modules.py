"""
Build script: Redesign all module pages (module-1..module-9) to the Nothing dark theme.

Reads each existing module HTML, extracts the inner content sections,
and wraps them in a new template based on the Stitch "lesson-nothing.html" design system.

Run:
    python rebuild_modules.py
"""

import re
from pathlib import Path
from html.parser import HTMLParser

# ---------------------------------------------------------------------------
# Module metadata
# ---------------------------------------------------------------------------

MODULES = [
    {
        "n": 1,
        "title": "Промпт-инженерия для PM",
        "phase": "01",
        "level": "Начальный",
        "level_color": "text-green-400",
        "tool": "ChatGPT / Claude",
        "time": "25 мин",
        "icon": "terminal",
    },
    {
        "n": 2,
        "title": "Исследование пользователей с AI",
        "phase": "02",
        "level": "Начальный",
        "level_color": "text-green-400",
        "tool": "ChatGPT / Claude",
        "time": "30 мин",
        "icon": "person_search",
    },
    {
        "n": 3,
        "title": "PRD и спецификации с AI",
        "phase": "03",
        "level": "Средний",
        "level_color": "text-yellow-400",
        "tool": "Claude",
        "time": "35 мин",
        "icon": "description",
    },
    {
        "n": 4,
        "title": "Анализ данных без кода",
        "phase": "04",
        "level": "Средний",
        "level_color": "text-yellow-400",
        "tool": "ChatGPT / Claude",
        "time": "40 мин",
        "icon": "analytics",
    },
    {
        "n": 5,
        "title": "Прототипирование с AI",
        "phase": "05",
        "level": "Средний",
        "level_color": "text-yellow-400",
        "tool": "Claude Code",
        "time": "30 мин",
        "icon": "brush",
    },
    {
        "n": 6,
        "title": "Автоматизация рутины",
        "phase": "06",
        "level": "Средний",
        "level_color": "text-yellow-400",
        "tool": "Claude Code",
        "time": "45 мин",
        "icon": "bolt",
    },
    {
        "n": 7,
        "title": "AI для A/B тестов",
        "phase": "07",
        "level": "Продвинутый",
        "level_color": "text-red-400",
        "tool": "Claude",
        "time": "35 мин",
        "icon": "science",
    },
    {
        "n": 8,
        "title": "Свой AI-инструмент",
        "phase": "08",
        "level": "Продвинутый",
        "level_color": "text-red-400",
        "tool": "Claude Code",
        "time": "60 мин",
        "icon": "build",
    },
    {
        "n": 9,
        "title": "Вайб-кодинг: создавай продукты голосом",
        "phase": "09",
        "level": "Продвинутый",
        "level_color": "text-red-400",
        "tool": "Stitch + Lovable + Claude Code",
        "time": "45 мин",
        "icon": "mic",
    },
]

STATIC_DIR = Path(__file__).resolve().parent / "static"


# ---------------------------------------------------------------------------
# Content extraction
# ---------------------------------------------------------------------------

def extract_content_sections(html: str) -> list[tuple[str, str]]:
    """Return a list of (heading_text, inner_html) for each content-block section.

    Each module has 2-3 <section class="content-block"> elements.
    We extract the heading (h2 or h3 with class content-heading) and the
    inner div (with class content-placeholder).
    """
    sections: list[tuple[str, str]] = []

    # Find all content-block sections
    pattern = re.compile(
        r'<section\s+class="content-block[^"]*">\s*'
        r'<h[23]\s+class="content-heading">(.+?)</h[23]>\s*'
        r'<div\s+id="[^"]*"\s+class="content-placeholder">(.*?)</div>\s*'
        r'</section>',
        re.DOTALL,
    )

    for m in pattern.finditer(html):
        heading = m.group(1).strip()
        body = m.group(2).strip()
        sections.append((heading, body))

    return sections


# ---------------------------------------------------------------------------
# HTML template
# ---------------------------------------------------------------------------

def build_page(mod: dict, sections: list[tuple[str, str]]) -> str:
    """Build the full Nothing-style HTML for a single module page."""

    n = mod["n"]
    title = mod["title"]
    phase = mod["phase"]
    level = mod["level"]
    level_color = mod["level_color"]
    tool = mod["tool"]
    time_str = mod["time"]
    icon = mod["icon"]

    # Prev / next links
    prev_link = ""
    if n > 1:
        prev_link = (
            f'<a href="/module/{n - 1}" '
            f'class="group flex items-center space-x-2 font-body text-xs tracking-[0.15em] uppercase '
            f'text-on-surface/60 hover:text-primary transition-colors">'
            f'<span class="material-symbols-outlined text-base">chevron_left</span>'
            f'<span>Предыдущий модуль</span></a>'
        )

    next_link = ""
    if n < 9:
        next_link = (
            f'<a href="/module/{n + 1}" '
            f'class="group flex items-center space-x-2 font-body text-xs tracking-[0.15em] uppercase '
            f'text-on-surface/60 hover:text-primary transition-colors ml-auto">'
            f'<span>Следующий модуль</span>'
            f'<span class="material-symbols-outlined text-base">chevron_right</span></a>'
        )

    # Build content sections HTML
    sections_html = _render_sections(sections)

    return f'''<!DOCTYPE html>
<html class="dark" lang="ru">
<head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Модуль {n}: {title} — AI.PM_LABS</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet"/>
<script>
tailwind.config = {{
    darkMode: "class",
    theme: {{
        extend: {{
            colors: {{
                "on-primary": "#690100",
                "on-secondary": "#2f3131",
                "primary-fixed-dim": "#ffb4a8",
                "surface-container-high": "#2a2a2a",
                "on-secondary-fixed-variant": "#454747",
                "surface-bright": "#393939",
                "secondary-fixed": "#e3e2e2",
                "inverse-surface": "#e2e2e2",
                "secondary-container": "#454747",
                "on-primary-container": "#5c0000",
                "error-container": "#93000a",
                "surface-tint": "#ffb4a8",
                "primary-container": "#ff5540",
                "secondary-fixed-dim": "#c6c6c6",
                "on-tertiary": "#2d3133",
                "inverse-on-surface": "#303030",
                "on-tertiary-fixed-variant": "#444749",
                "surface-container-low": "#1b1b1b",
                "on-primary-fixed-variant": "#930100",
                "background": "#131313",
                "on-tertiary-fixed": "#191c1e",
                "surface-container-lowest": "#0e0e0e",
                "outline": "#b18780",
                "surface-dim": "#131313",
                "error": "#ffb4ab",
                "on-surface-variant": "#ebbbb4",
                "inverse-primary": "#c00100",
                "primary-fixed": "#ffdad4",
                "on-primary-fixed": "#410000",
                "primary": "#ffb4a8",
                "on-secondary-container": "#b5b5b5",
                "secondary": "#c6c6c6",
                "on-secondary-fixed": "#1a1c1c",
                "surface-container": "#1f1f1f",
                "tertiary-fixed-dim": "#c4c7c9",
                "on-error-container": "#ffdad6",
                "tertiary-fixed": "#e0e3e5",
                "on-surface": "#e2e2e2",
                "surface-container-highest": "#353535",
                "surface-variant": "#353535",
                "tertiary": "#c4c7c9",
                "tertiary-container": "#8e9193",
                "on-background": "#e2e2e2",
                "on-error": "#690005",
                "outline-variant": "#603e39",
                "on-tertiary-container": "#272a2c",
                "surface": "#131313"
            }},
            fontFamily: {{
                "headline": ["Space Grotesk"],
                "body": ["Inter"],
                "label": ["Space Grotesk"]
            }},
            borderRadius: {{"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"}},
        }},
    }},
}}
</script>
<style>
.dot-matrix {{
    background-image: radial-gradient(circle, currentColor 1px, transparent 1px);
    background-size: 4px 4px;
}}
.glass-panel {{
    backdrop-filter: blur(20px);
    background-color: rgba(53, 53, 53, 0.6);
}}
.material-symbols-outlined {{
    font-variation-settings: 'FILL' 0, 'wght' 300, 'GRAD' 0, 'opsz' 24;
    font-size: 20px;
}}

/* Content prose styles */
.module-prose p {{
    margin-bottom: 1rem;
    line-height: 1.75;
    color: rgba(226, 226, 226, 0.8);
}}
.module-prose h3 {{
    font-family: "Inter", sans-serif;
    font-size: 1.25rem;
    font-weight: 600;
    color: #e2e2e2;
    margin-top: 2rem;
    margin-bottom: 0.75rem;
    letter-spacing: -0.01em;
}}
.module-prose h4 {{
    font-family: "Inter", sans-serif;
    font-size: 1.05rem;
    font-weight: 600;
    color: #e2e2e2;
    margin-top: 1.75rem;
    margin-bottom: 0.6rem;
    letter-spacing: -0.01em;
}}
.module-prose strong {{
    color: #e2e2e2;
    font-weight: 600;
}}
.module-prose em {{
    color: rgba(226, 226, 226, 0.7);
}}
.module-prose a {{
    color: #ffb4a8;
    text-decoration: underline;
    text-underline-offset: 2px;
}}
.module-prose a:hover {{
    color: #ffdad4;
}}
.module-prose blockquote {{
    border-left: 3px solid #ffb4a8;
    padding: 0.75rem 1.25rem;
    margin: 1.25rem 0;
    background: rgba(31, 31, 31, 0.8);
    border-radius: 0 0.125rem 0.125rem 0;
}}
.module-prose blockquote p {{
    margin-bottom: 0.5rem;
    color: rgba(226, 226, 226, 0.7);
    font-style: italic;
}}
.module-prose blockquote p:last-child {{
    margin-bottom: 0;
}}
.module-prose pre {{
    background: #0e0e0e;
    border: 1px solid rgba(96, 62, 57, 0.3);
    padding: 1rem 1.25rem;
    margin: 1rem 0;
    overflow-x: auto;
    border-radius: 0.25rem;
    font-size: 0.85rem;
    line-height: 1.6;
}}
.module-prose pre code {{
    color: rgba(226, 226, 226, 0.75);
    background: none;
    padding: 0;
    border: none;
    font-size: inherit;
}}
.module-prose code {{
    background: rgba(31, 31, 31, 0.8);
    color: #ffb4a8;
    padding: 0.15rem 0.4rem;
    border-radius: 0.125rem;
    font-size: 0.875em;
    border: 1px solid rgba(96, 62, 57, 0.2);
}}
.module-prose ul {{
    list-style: none;
    padding-left: 0;
    margin: 0.75rem 0;
}}
.module-prose ul > li {{
    position: relative;
    padding-left: 1.5rem;
    margin-bottom: 0.5rem;
    line-height: 1.7;
    color: rgba(226, 226, 226, 0.8);
}}
.module-prose ul > li::before {{
    content: "";
    position: absolute;
    left: 0;
    top: 0.65rem;
    width: 6px;
    height: 6px;
    background: #ffb4a8;
    border-radius: 1px;
}}
.module-prose ol {{
    list-style: none;
    padding-left: 0;
    margin: 0.75rem 0;
    counter-reset: ol-counter;
}}
.module-prose ol > li {{
    position: relative;
    padding-left: 2rem;
    margin-bottom: 0.6rem;
    line-height: 1.7;
    color: rgba(226, 226, 226, 0.8);
    counter-increment: ol-counter;
}}
.module-prose ol > li::before {{
    content: counter(ol-counter);
    position: absolute;
    left: 0;
    top: 0;
    font-family: "Inter", sans-serif;
    font-size: 0.75rem;
    font-weight: 700;
    color: #ffb4a8;
    background: rgba(255, 85, 64, 0.12);
    width: 1.4rem;
    height: 1.4rem;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 0.125rem;
}}
/* Nested lists */
.module-prose ul ul,
.module-prose ol ul,
.module-prose ul ol,
.module-prose ol ol {{
    margin-top: 0.35rem;
    margin-bottom: 0.35rem;
}}
.module-prose table {{
    width: 100%;
    border-collapse: collapse;
    margin: 1rem 0;
    font-size: 0.875rem;
}}
.module-prose thead th {{
    font-family: "Inter", sans-serif;
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: rgba(226, 226, 226, 0.6);
    background: #1b1b1b;
    padding: 0.6rem 0.75rem;
    text-align: left;
    border-bottom: 1px solid rgba(96, 62, 57, 0.3);
    font-weight: 600;
}}
.module-prose tbody td {{
    padding: 0.6rem 0.75rem;
    border-bottom: 1px solid rgba(96, 62, 57, 0.12);
    color: rgba(226, 226, 226, 0.75);
    vertical-align: top;
}}
.module-prose tbody tr:hover {{
    background: rgba(42, 42, 42, 0.4);
}}
.module-prose hr {{
    border: none;
    height: 1px;
    background: rgba(96, 62, 57, 0.25);
    margin: 2rem 0;
}}
.module-prose .note,
.module-prose .data-block {{
    background: rgba(31, 31, 31, 0.6);
    border: 1px solid rgba(96, 62, 57, 0.2);
    padding: 0.75rem 1rem;
    border-radius: 0.25rem;
    margin: 1rem 0;
}}
.module-prose .step-label {{
    font-family: "Inter", sans-serif;
    font-weight: 600;
    color: #ffb4a8;
    font-size: 0.9rem;
    margin-top: 1.5rem;
    margin-bottom: 0.5rem;
}}
.module-prose .table-wrap {{
    overflow-x: auto;
    margin: 1rem 0;
}}
/* Checklist items */
.module-prose .checklist {{
    list-style: none;
    padding-left: 0;
}}
.module-prose .checklist li {{
    padding-left: 0;
    margin-bottom: 0.4rem;
}}
.module-prose .checklist li::before {{
    display: none;
}}
.module-prose .checklist label {{
    display: flex;
    align-items: flex-start;
    gap: 0.5rem;
    color: rgba(226, 226, 226, 0.75);
    font-size: 0.9rem;
    cursor: pointer;
}}
.module-prose .checklist input[type="checkbox"] {{
    margin-top: 0.3rem;
    accent-color: #ffb4a8;
    flex-shrink: 0;
}}

/* Module completion checkbox */
.completion-checkbox {{
    display: flex;
    align-items: center;
    gap: 0.75rem;
    cursor: pointer;
    padding: 1rem 1.25rem;
    background: rgba(31, 31, 31, 0.6);
    border: 1px solid rgba(96, 62, 57, 0.2);
    border-radius: 0.25rem;
    transition: all 0.2s;
}}
.completion-checkbox:hover {{
    border-color: rgba(255, 180, 168, 0.3);
    background: rgba(42, 42, 42, 0.5);
}}
.completion-checkbox input[type="checkbox"] {{
    width: 1.1rem;
    height: 1.1rem;
    accent-color: #ffb4a8;
    cursor: pointer;
}}
.completion-checkbox span {{
    font-family: "Inter", sans-serif;
    font-size: 0.8rem;
    font-weight: 500;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: rgba(226, 226, 226, 0.7);
}}
</style>
</head>
<body class="bg-background text-on-surface font-body selection:bg-primary-container selection:text-on-primary-container">

<!-- Top Navigation Bar -->
<nav class="fixed top-0 w-full z-50 bg-[#131313]/60 backdrop-blur-xl flex justify-between items-center px-6 md:px-8 h-16">
    <a href="/" class="font-headline text-xl font-bold text-on-surface tracking-tighter hover:text-primary transition-colors">AI.PM_LABS</a>
    <a class="font-body uppercase tracking-[0.05em] text-sm text-on-surface/60 hover:text-primary transition-colors duration-300 flex items-center space-x-1" href="/"><span class="material-symbols-outlined text-base">arrow_back</span><span>Все модули</span></a>
</nav>

<!-- Main Content -->
<main class="pt-20 pb-16 min-h-screen">
    <div class="max-w-4xl mx-auto px-6 md:px-8">

        <!-- Back link -->
        <a href="/" class="inline-flex items-center space-x-2 text-on-surface/50 hover:text-primary transition-colors mb-8 group">
            <span class="material-symbols-outlined text-base">arrow_back</span>
            <span class="font-body text-xs tracking-[0.1em] uppercase">Назад к модулям</span>
        </a>

        <!-- Module Header -->
        <header class="mb-12">
            <!-- Phase label -->
            <div class="flex items-center space-x-4 mb-4">
                <span class="font-headline text-[0.6875rem] text-primary tracking-[0.3em] uppercase opacity-80">MODULE_{phase}</span>
                <div class="h-[1px] w-12 bg-outline-variant/30"></div>
                <span class="font-body text-[0.6875rem] text-on-surface/40 tracking-[0.3em] uppercase">{level}</span>
            </div>
            <!-- Title -->
            <h1 class="font-body text-3xl md:text-4xl lg:text-5xl font-bold tracking-tighter text-on-surface mb-6">{title}</h1>
            <!-- Meta badges -->
            <div class="flex flex-wrap items-center gap-3">
                <span class="inline-flex items-center space-x-1.5 px-3 py-1.5 bg-surface-container border border-outline-variant/15 font-body text-[0.625rem] tracking-[0.15em] uppercase {level_color}">
                    <span class="material-symbols-outlined text-sm">signal_cellular_alt</span>
                    <span>{level}</span>
                </span>
                <span class="inline-flex items-center space-x-1.5 px-3 py-1.5 bg-surface-container border border-outline-variant/15 font-body text-[0.625rem] tracking-[0.15em] uppercase text-on-surface/60">
                    <span class="material-symbols-outlined text-sm">{icon}</span>
                    <span>{tool}</span>
                </span>
                <span class="inline-flex items-center space-x-1.5 px-3 py-1.5 bg-surface-container border border-outline-variant/15 font-body text-[0.625rem] tracking-[0.15em] uppercase text-on-surface/60">
                    <span class="material-symbols-outlined text-sm">schedule</span>
                    <span>{time_str}</span>
                </span>
            </div>
        </header>

        <!-- Content Sections -->
        <article class="module-page">
{sections_html}

            <!-- Completion checkbox -->
            <div class="mt-12 mb-8">
                <label class="completion-checkbox">
                    <input type="checkbox" class="module-checkbox" data-module="{n}">
                    <span>Задание выполнено</span>
                </label>
            </div>

            <!-- Prev / Next Navigation -->
            <nav class="flex items-center justify-between py-8 border-t border-outline-variant/15">
                {prev_link}
                {next_link}
            </nav>
        </article>

    </div>
</main>

<!-- Footer -->
<footer class="w-full py-12 px-6 md:px-8 bg-background border-t border-on-surface/10">
    <div class="flex flex-col md:flex-row justify-between items-center gap-4">
        <div class="font-label text-[10px] uppercase tracking-[0.2em] text-on-surface/30">
            AI.PM_LABS 2026
        </div>
        <div class="flex gap-8">
            <a class="font-label text-[10px] uppercase tracking-[0.2em] text-on-surface/30 hover:text-on-surface transition-colors" href="/">Модули</a>
        </div>
    </div>
</footer>

<!-- Dot-matrix decorative strip -->
<div class="h-6 w-full dot-matrix opacity-5 text-primary"></div>

<script src="/static/app.js"></script>
</body>
</html>'''


# ---------------------------------------------------------------------------
# Section rendering
# ---------------------------------------------------------------------------

# Map Russian section headings to icons
SECTION_ICONS = {
    "Теория": "school",
    "Пример": "code_blocks",
    "Твоё задание": "task_alt",
}

SECTION_HEADING_LABELS = {
    "Теория": "THEORY",
    "Пример": "EXAMPLE",
    "Твоё задание": "ASSIGNMENT",
}


def _render_sections(sections: list[tuple[str, str]]) -> str:
    parts = []
    for heading, body in sections:
        icon = SECTION_ICONS.get(heading, "article")
        label = SECTION_HEADING_LABELS.get(heading, heading.upper())
        is_task = heading == "Твоё задание"

        # Pick distinct border accent for the task section
        border_class = "border-primary-container/30" if is_task else "border-outline-variant/15"
        accent_dot = "bg-primary-container" if is_task else "bg-primary"

        parts.append(f'''
            <!-- Section: {heading} -->
            <section class="mb-12">
                <div class="flex items-center space-x-3 mb-6">
                    <div class="w-2 h-2 {accent_dot}"></div>
                    <h2 class="font-body text-xs tracking-[0.2em] uppercase text-on-surface/80">{heading}</h2>
                    <div class="h-[1px] flex-1 bg-outline-variant/15"></div>
                    <span class="font-headline text-[0.6rem] tracking-[0.3em] uppercase text-on-surface/30">{label}</span>
                </div>
                <div class="module-prose pl-0 md:pl-5 border-l-0 md:border-l {border_class}">
                    {body}
                </div>
            </section>''')

    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    for mod in MODULES:
        n = mod["n"]
        src_path = STATIC_DIR / f"module-{n}.html"

        if not src_path.exists():
            print(f"  [SKIP] module-{n}.html not found")
            continue

        html = src_path.read_text(encoding="utf-8")
        sections = extract_content_sections(html)

        if not sections:
            print(f"  [WARN] module-{n}.html: no content sections found")
            continue

        new_html = build_page(mod, sections)
        src_path.write_text(new_html, encoding="utf-8")

        size_kb = len(new_html.encode("utf-8")) / 1024
        print(f"  [OK]   module-{n}.html  ({len(sections)} sections, {size_kb:.1f} KB)")

    print("\nDone. All module pages have been rebuilt.")


if __name__ == "__main__":
    main()
