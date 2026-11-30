"""Тесты для модуля toc_generator."""
import pytest
from src.toc_generator import MarkdownTocParser


@pytest.fixture
def parser() -> MarkdownTocParser:
    """Фикстура для создания экземпляра парсера."""
    return MarkdownTocParser()


def test_extract_and_generate_toc(parser: MarkdownTocParser) -> None:
    """Проверяет генерацию оглавления и структуру ссылок."""
    sample_md = "# Введение\n## Цели\n### Подзадача"
    toc = parser.generate_toc(sample_md, max_depth=3)
    assert "- [Введение](#введение)" in toc
    assert "  - [Цели](#цели)" in toc
    assert "    - [Подзадача](#подзадача)" in toc


def test_ignore_headings_inside_code_blocks(parser: MarkdownTocParser) -> None:
    """Проверяет, что заголовки внутри блоков кода игнорируются."""
    sample_md = "# Настоящий заголовок\n```\n# Ненастоящий заголовок\n```"
    headings = parser.extract_headings(sample_md)
    assert len(headings) == 1
    assert headings[0].title == "Настоящий заголовок"


def test_invalid_max_depth(parser: MarkdownTocParser) -> None:
    """Проверяет выброс исключения при неверной глубине."""
    with pytest.raises(ValueError):
        parser.generate_toc("# Заголовок", max_depth=0)