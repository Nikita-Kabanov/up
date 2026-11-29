# Модуль парсинга документации и формирования оглавления (ToC Generator)

![CI Pipeline](https://github.com/USERNAME/REPO/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Coverage](https://img.shields.io/badge/coverage-95%25-brightgreen)

Модуль для автоматического извлечения заголовков из Markdown-документации и генерации структурированного оглавления (Table of Contents) с GitHub-совместимыми якорными ссылками.

## Архитектура проекта

```text
├── .github/
│   ├── ISSUE_TEMPLATE/        # Шаблоны задач (Bug / Feature)
│   ├── workflows/ci.yml       # CI-конвейер (Pylint + Pytest)
│   └── PULL_REQUEST_TEMPLATE.md
├── src/
│   └── toc_generator.py       # Основная логика парсинга и генерации ToC
├── tests/
│   └── test_toc_generator.py  # Модульные тесты (pytest)
├── .pre-commit-config.yaml    # Хуки проверки стиля перед коммитом
├── requirements.txt           # Зависимости проекта
└── README.md
```

## Установка и запуск

1. Клонируйте репозиторий и перейдите в директорию проекта:
   ```bash
   git clone https://github.com/USERNAME/REPO.git
   cd REPO
   ```
2. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
3. Запустите модульные тесты с отчётом о покрытии:
   ```bash
   pytest --cov=src --cov-report=term-missing
   ```

## Пример использования

```python
from src.toc_generator import MarkdownTocParser

md_text = """# Введение
## Цели и задачи
### Подзадача 1
"""

parser = MarkdownTocParser()
print(parser.generate_toc(md_text, max_depth=3))
```

**Результат:**
```markdown
- [Введение](#введение)
  - [Цели и задачи](#цели-и-задачи)
    - [Подзадача 1](#подзадача-1)
```

## Авторы
Студенты группы **3-1П11** ОГБПОУ «Костромской политехнический колледж»:
- Кабанов Никита М.
- Смирнов Данил С.
