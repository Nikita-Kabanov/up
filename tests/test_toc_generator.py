"""Модуль для генерации оглавления Markdown."""
import pytest
from src.toc_generator import MarkdownTocParser


@pytest.fixture
def parser() -> MarkdownTocParser:
    return MarkdownTocParser()


def test_extract_and_generate_toc(parser: MarkdownTocParser) -> None:
    sample_md = """# Введение
Текст раздела.
## Цели и задачи
### Подзадача 1
#### Глубокий заголовок
"""
    toc = parser.generate_toc(sample_md, max_depth=3)
    expected = (
        "- [Введение](#введение)\n"
        "  - [Цели и задачи](#цели-и-задачи)\n"
        "    - [Подзадача 1](#подзадача-1)"
    )
    assert toc == expected


def test_ignore_headings_inside_code_blocks(parser: MarkdownTocParser) -> None:
    sample_md = """# Реальный заголовок
```python
# Комментарий в коде, не заголовок
def foo():
    pass
```
## Второй заголовок
"""
    headings = parser.extract_headings(sample_md)
    assert len(headings) == 2
    assert headings[0].title == "Реальный заголовок"
    assert headings[1].title == "Второй заголовок"


def test_invalid_max_depth_raises_error(parser: MarkdownTocParser) -> None:
    with pytest.raises(ValueError):
        parser.generate_toc("# Заголовок", max_depth=0)
