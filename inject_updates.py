"""
Inject vibe coding content updates into module pages 5, 6, 8.
Create new module 9 page.
Update landing page to add module 9.
Update TOTAL_MODULES in app.js from 8 to 9.
"""
import re
import os

STATIC = os.path.join(os.path.dirname(__file__), "static")


def read_file(path):
    with open(path, "r") as f:
        return f.read()


def write_file(path, content):
    with open(path, "w") as f:
        f.write(content)
    print(f"Updated {path} ({len(content):,} bytes)")


def extract_html_blocks(md_content):
    """Extract HTML blocks from markdown code fences."""
    blocks = re.findall(r'```html\n(.*?)```', md_content, re.DOTALL)
    return blocks


def main():
    updates_md = read_file(os.path.join(os.path.dirname(__file__), "content_updates.md"))

    # Parse sections from content_updates.md
    sections = re.split(r'^## ', updates_md, flags=re.MULTILINE)

    module5_section = next(s for s in sections if 'Модуль 5' in s or 'Модуля 5' in s)
    module6_section = next(s for s in sections if 'Модуль 6' in s or 'Модуля 6' in s)
    module8_section = next(s for s in sections if 'Модуль 8' in s or 'Модуля 8' in s)
    module9_section = next(s for s in sections if 'Модуль 9' in s or 'Модуля 9' in s)

    m5_blocks = extract_html_blocks(module5_section)
    m6_blocks = extract_html_blocks(module6_section)
    m8_blocks = extract_html_blocks(module8_section)
    m9_blocks = extract_html_blocks(module9_section)

    # === Module 5: Append new theory and example ===
    m5_path = os.path.join(STATIC, "module-5.html")
    m5_html = read_file(m5_path)

    # Append new theory content after existing theory div content
    if len(m5_blocks) >= 1:
        m5_html = m5_html.replace(
            '</div>\n            </section>\n\n            <section class="content-block">\n              <h3 class="content-heading">Пример</h3>\n              <div id="module-5-example"',
            '\n' + m5_blocks[0] + '\n</div>\n            </section>\n\n            <section class="content-block">\n              <h3 class="content-heading">Пример</h3>\n              <div id="module-5-example"',
            1
        )
    if len(m5_blocks) >= 2:
        # Append new example after existing example
        m5_html = m5_html.replace(
            '</div>\n            </section>\n\n            <section class="content-block content-block--task">\n              <h3 class="content-heading">Твоё задание</h3>\n              <div id="module-5-task"',
            '\n' + m5_blocks[1] + '\n</div>\n            </section>\n\n            <section class="content-block content-block--task">\n              <h3 class="content-heading">Твоё задание</h3>\n              <div id="module-5-task"',
            1
        )
    write_file(m5_path, m5_html)

    # === Module 6: Append new theory ===
    m6_path = os.path.join(STATIC, "module-6.html")
    m6_html = read_file(m6_path)

    if len(m6_blocks) >= 1:
        m6_html = m6_html.replace(
            '</div>\n            </section>\n\n            <section class="content-block">\n              <h3 class="content-heading">Пример</h3>\n              <div id="module-6-example"',
            '\n' + m6_blocks[0] + '\n</div>\n            </section>\n\n            <section class="content-block">\n              <h3 class="content-heading">Пример</h3>\n              <div id="module-6-example"',
            1
        )
    write_file(m6_path, m6_html)

    # === Module 8: Replace theory, add example, replace task ===
    m8_path = os.path.join(STATIC, "module-8.html")
    m8_html = read_file(m8_path)

    # Add new theory after existing (append, don't replace to be safe)
    if len(m8_blocks) >= 1:
        # Find the end of theory section and insert before it
        m8_html = m8_html.replace(
            '</div>\n            </section>\n\n            <section class="content-block">\n              <h3 class="content-heading">Пример</h3>\n              <div id="module-8-example"',
            '\n' + m8_blocks[0] + '\n</div>\n            </section>\n\n            <section class="content-block">\n              <h3 class="content-heading">Пример</h3>\n              <div id="module-8-example"',
            1
        )
    if len(m8_blocks) >= 2:
        # Add new example after existing
        m8_html = m8_html.replace(
            '</div>\n            </section>\n\n            <section class="content-block content-block--task">\n              <h3 class="content-heading">Твоё задание</h3>\n              <div id="module-8-task"',
            '\n' + m8_blocks[1] + '\n</div>\n            </section>\n\n            <section class="content-block content-block--task">\n              <h3 class="content-heading">Твоё задание</h3>\n              <div id="module-8-task"',
            1
        )
    if len(m8_blocks) >= 3:
        # Replace task content
        task_pattern = r'(<div id="module-8-task" class="content-placeholder">)(.*?)(</div>\s*</section>)'
        m8_html = re.sub(
            task_pattern,
            r'\1\n' + m8_blocks[2] + r'\n\3',
            m8_html,
            count=1,
            flags=re.DOTALL
        )

    # Update module 8 navigation: add "next" link to module 9
    m8_html = m8_html.replace(
        '<nav class="module-nav-bottom">\n        <a href="/module/7" class="nav-prev">&larr; Предыдущий модуль</a>\n        \n      </nav>',
        '<nav class="module-nav-bottom">\n        <a href="/module/7" class="nav-prev">&larr; Предыдущий модуль</a>\n        <a href="/module/9" class="nav-next">Следующий модуль &rarr;</a>\n      </nav>'
    )
    write_file(m8_path, m8_html)

    # === Module 9: Create new page ===
    m9_content = m9_blocks[0] if m9_blocks else ""

    # Split module 9 content into theory, example, task sections
    # The content has h4 headers that we can use to split
    m9_theory_parts = []
    m9_example_parts = []
    m9_task_parts = []

    # For module 9, put everything in theory/example/task structure
    # Split by the horizontal rules which separate theory, example, and task
    m9_parts = re.split(r'<hr>', m9_content)

    m9_theory = m9_parts[0] if len(m9_parts) > 0 else ""
    m9_example = m9_parts[1] if len(m9_parts) > 1 else ""
    m9_task = m9_parts[2] if len(m9_parts) > 2 else ""
    # If there's a 4th part (closing section), append to task
    if len(m9_parts) > 3:
        m9_task += '\n<hr>\n' + m9_parts[3]

    m9_page = f'''<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Модуль 9: Вайб-кодинг — AI для Product Manager</title>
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
        <span class="module-number">09</span>
        <h1 class="module-page-title">Вайб-кодинг: создавай продукты голосом</h1>
        <div class="module-badges">
          <span class="badge badge-advanced">Продвинутый</span>
          <span class="badge badge-tool">Stitch + Lovable + Claude Code</span>
          <span class="badge badge-time">45 мин</span>
        </div>
      </header>

      <section class="content-block">
        <h2 class="content-heading">Теория</h2>
        <div id="module-9-theory" class="content-placeholder">
{m9_theory}
        </div>
      </section>

      <section class="content-block">
        <h2 class="content-heading">Пример</h2>
        <div id="module-9-example" class="content-placeholder">
{m9_example}
        </div>
      </section>

      <section class="content-block content-block--task">
        <h2 class="content-heading">Твоё задание</h2>
        <div id="module-9-task" class="content-placeholder">
{m9_task}
        </div>
      </section>

      <div class="checkbox-row-standalone">
        <label class="checkbox-row">
          <input type="checkbox" class="module-checkbox" data-module="9">
          <span class="checkbox-custom"></span>
          <span class="checkbox-label">Задание выполнено</span>
        </label>
      </div>

      <nav class="module-nav-bottom">
        <a href="/module/8" class="nav-prev">&larr; Предыдущий модуль</a>

      </nav>
    </div>
  </article>

  <footer class="footer">
    <div class="container"><p>Создано с Claude Code</p></div>
  </footer>

  <script src="/static/app.js"></script>
</body>
</html>'''

    write_file(os.path.join(STATIC, "module-9.html"), m9_page)

    # === Update landing page: add module 9 card ===
    index_path = os.path.join(STATIC, "index.html")
    index_html = read_file(index_path)

    # Update hero meta
    index_html = index_html.replace(
        '8 модулей',
        '9 модулей'
    )

    # Update progress text
    index_html = index_html.replace(
        '0 из 8',
        '0 из 9'
    )

    # Add module 9 card before closing div of modules section
    module9_card = '''
      <a href="/module/9" class="module-card-link" data-module="9">
        <div class="module-header-top">
          <span class="module-number">09</span>
          <div class="module-badges">
            <span class="badge badge-advanced">Продвинутый</span>
            <span class="badge badge-tool">Stitch + Lovable + Claude Code</span>
            <span class="badge badge-time">45 мин</span>
          </div>
        </div>
        <h2 class="module-title">Вайб-кодинг: создавай продукты голосом</h2>
        <p class="module-description">Полный пайплайн: дизайн в Stitch, сборка в Lovable или Claude Code, деплой на Render</p>
        <div class="module-card-footer">
          <span class="module-status" id="status-9">Начать</span>
          <svg class="module-arrow" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>
        </div>
      </a>'''

    index_html = index_html.replace(
        '    </div>\n  </main>',
        module9_card + '\n    </div>\n  </main>'
    )
    write_file(index_path, index_html)

    # === Update app.js: change TOTAL_MODULES to 9 ===
    js_path = os.path.join(STATIC, "app.js")
    js_content = read_file(js_path)
    js_content = js_content.replace(
        'var TOTAL_MODULES = 8;',
        'var TOTAL_MODULES = 9;'
    )
    write_file(js_path, js_content)

    # === Update server.py: no change needed (wildcard route handles it) ===

    print("\nDone! All updates applied.")


if __name__ == "__main__":
    main()
