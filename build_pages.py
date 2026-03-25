"""
Build multi-page site from single-page index.html.
Extracts each module into its own HTML page and creates a landing page.
"""

import re
import os

STATIC = os.path.join(os.path.dirname(__file__), "static")

MODULE_META = [
    {"num": 1, "title": "Промпт-инженерия для PM", "badge_class": "badge-beginner", "badge_text": "Начальный", "tool": "ChatGPT / Claude", "time": "25 мин", "desc": "Научишься формулировать запросы к AI по фреймворку RCTFC и получать точные результаты"},
    {"num": 2, "title": "Исследование пользователей с AI", "badge_class": "badge-beginner", "badge_text": "Начальный", "tool": "ChatGPT / Claude", "time": "30 мин", "desc": "Анализ отзывов из App Store, кластеризация фидбека и поиск инсайтов"},
    {"num": 3, "title": "PRD и спецификации с AI", "badge_class": "badge-intermediate", "badge_text": "Средний", "tool": "Claude", "time": "35 мин", "desc": "Создание PRD, user stories и acceptance criteria с помощью итеративного диалога с AI"},
    {"num": 4, "title": "Анализ данных без кода", "badge_class": "badge-intermediate", "badge_text": "Средний", "tool": "ChatGPT / Claude", "time": "40 мин", "desc": "Загрузка данных в AI, анализ метрик, когорт и построение графиков без кода"},
    {"num": 5, "title": "Прототипирование с AI", "badge_class": "badge-intermediate", "badge_text": "Средний", "tool": "Claude Code", "time": "30 мин", "desc": "Создание интерактивных HTML-прототипов через Claude Code без навыков программирования"},
    {"num": 6, "title": "Автоматизация рутины", "badge_class": "badge-intermediate", "badge_text": "Средний", "tool": "Claude Code", "time": "45 мин", "desc": "Автоматические отчёты, мониторинг конкурентов и парсинг данных"},
    {"num": 7, "title": "AI для A/B тестов", "badge_class": "badge-advanced", "badge_text": "Продвинутый", "tool": "Claude", "time": "35 мин", "desc": "Дизайн экспериментов, расчёт выборки и анализ результатов с AI"},
    {"num": 8, "title": "Свой AI-инструмент", "badge_class": "badge-advanced", "badge_text": "Продвинутый", "tool": "Claude Code", "time": "60 мин", "desc": "Капстоун: создай своё AI-приложение и задеплой на Render.com"},
]


def extract_module_content(html: str, module_num: int) -> str:
    """Extract the inner content of a module (between module-content div tags)."""
    pattern = rf'<!-- Module {module_num} -->.*?<div class="module-content">(.*?)</div>\s*</div>\s*</article>'
    match = re.search(pattern, html, re.DOTALL)
    if not match:
        raise ValueError(f"Module {module_num} not found")
    return match.group(1).strip()


def build_module_page(module_num: int, content: str, meta: dict) -> str:
    """Build a complete HTML page for one module."""
    prev_link = ""
    next_link = ""
    if module_num > 1:
        prev_link = f'<a href="/module/{module_num - 1}" class="nav-prev">&larr; Предыдущий модуль</a>'
    if module_num < 8:
        next_link = f'<a href="/module/{module_num + 1}" class="nav-next">Следующий модуль &rarr;</a>'

    return f'''<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Модуль {module_num}: {meta["title"]} — AI для Product Manager</title>
  <link rel="stylesheet" href="/static/style.css">
</head>
<body>

  <nav class="module-nav-top">
    <div class="container">
      <a href="/" class="back-link">&larr; Назад к модулям</a>
    </div>
  </nav>

  <article class="module-page">
    <div class="container">
      <header class="module-page-header">
        <span class="module-number">0{module_num}</span>
        <h1 class="module-page-title">{meta["title"]}</h1>
        <div class="module-badges">
          <span class="badge {meta["badge_class"]}">{meta["badge_text"]}</span>
          <span class="badge badge-tool">{meta["tool"]}</span>
          <span class="badge badge-time">{meta["time"]}</span>
        </div>
      </header>

{content}

      <div class="checkbox-row-standalone">
        <label class="checkbox-row">
          <input type="checkbox" class="module-checkbox" data-module="{module_num}">
          <span class="checkbox-custom"></span>
          <span class="checkbox-label">Задание выполнено</span>
        </label>
      </div>

      <nav class="module-nav-bottom">
        {prev_link}
        {next_link}
      </nav>
    </div>
  </article>

  <footer class="footer">
    <div class="container"><p>Создано с Claude Code</p></div>
  </footer>

  <script src="/static/app.js"></script>
</body>
</html>'''


def build_landing_page() -> str:
    """Build the new landing page with card links."""
    cards = []
    for m in MODULE_META:
        n = m["num"]
        cards.append(f'''
      <a href="/module/{n}" class="module-card-link" data-module="{n}">
        <div class="module-header-top">
          <span class="module-number">0{n}</span>
          <div class="module-badges">
            <span class="badge {m["badge_class"]}">{m["badge_text"]}</span>
            <span class="badge badge-tool">{m["tool"]}</span>
            <span class="badge badge-time">{m["time"]}</span>
          </div>
        </div>
        <h2 class="module-title">{m["title"]}</h2>
        <p class="module-description">{m["desc"]}</p>
        <div class="module-card-footer">
          <span class="module-status" id="status-{n}">Начать</span>
          <svg class="module-arrow" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>
        </div>
      </a>''')

    return f'''<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>AI для Product Manager</title>
  <link rel="stylesheet" href="/static/style.css">
</head>
<body>

  <!-- Hero -->
  <header class="hero">
    <div class="container">
      <p class="hero-label">Курс 2026</p>
      <h1 class="hero-title">AI для Product Manager</h1>
      <p class="hero-subtitle">Практический курс: от промптов до собственных AI-инструментов</p>
      <p class="hero-meta">8 модулей &bull; От новичка до продвинутого &bull; Задания на реальных кейсах Babel</p>
    </div>
  </header>

  <!-- Progress -->
  <section class="progress-section">
    <div class="container">
      <div class="progress-header">
        <span class="progress-label">Прогресс курса</span>
        <span class="progress-value" id="progress-value">0 из 8</span>
      </div>
      <div class="progress-track">
        <div class="progress-bar" id="progress-bar" style="width: 0%"></div>
      </div>
    </div>
  </section>

  <!-- Modules -->
  <main class="modules-section">
    <div class="container">
{"".join(cards)}
    </div>
  </main>

  <footer class="footer">
    <div class="container"><p>Создано с Claude Code</p></div>
  </footer>

  <script src="/static/app.js"></script>
</body>
</html>'''


def main():
    with open(os.path.join(STATIC, "index.html"), "r") as f:
        original_html = f.read()

    # 1. Extract and write module pages
    for meta in MODULE_META:
        n = meta["num"]
        content = extract_module_content(original_html, n)
        # Remove the checkbox-row from the extracted content (we add our own)
        content = re.sub(
            r'\s*<label class="checkbox-row">.*?</label>\s*',
            "",
            content,
            flags=re.DOTALL,
        )
        page = build_module_page(n, content, meta)
        path = os.path.join(STATIC, f"module-{n}.html")
        with open(path, "w") as f:
            f.write(page)
        print(f"Created {path} ({len(page):,} bytes)")

    # 2. Write new landing page
    landing = build_landing_page()
    landing_path = os.path.join(STATIC, "index.html")
    with open(landing_path, "w") as f:
        f.write(landing)
    print(f"Replaced {landing_path} ({len(landing):,} bytes)")


if __name__ == "__main__":
    main()
