"""Модуль для генерации оглавления Markdown."""
import re
from dataclasses import dataclass
from typing import List


@dataclass
class Heading:
    """Модель заголовка документа Markdown."""
    level: int
    title: str
    anchor: str
    line_number: int


class MarkdownTocParser:
    """Парсер заголовков Markdown и генератор оглавления (ToC)."""

    HEADING_PATTERN = re.compile(r"^(#{1,6})\s+(.+?)\s*$")

    @staticmethod
    def slugify(text: str) -> str:
        """Преобразует текст заголовка в GitHub-совместимый якорь."""
        slug = text.lower().strip()
        slug = re.sub(r"[^\w\s\-]", "", slug)
        slug = re.sub(r"\s+", "-", slug)
        return slug

    def extract_headings(self, content: str) -> List[Heading]:
        """Извлекает список заголовков, игнорируя блоки кода ```."""
        headings: List[Heading] = []
        in_code_block = False

        for idx, line in enumerate(content.splitlines(), start=1):
            stripped = line.strip()
            if stripped.startswith("```"):
                in_code_block = not in_code_block
                continue

            if in_code_block:
                continue

            match = self.HEADING_PATTERN.match(line)
            if match:
                level = len(match.group(1))
                title = match.group(2)
                anchor = self.slugify(title)
                headings.append(Heading(level, title, anchor, idx))

        return headings

    def generate_toc(self, content: str, max_depth: int = 3) -> str:
        """Формирует текстовое оглавление в формате маркированного списка."""
        if not 1 <= max_depth <= 6:
            raise ValueError("Глубина оглавления должна быть от 1 до 6.")

        headings = self.extract_headings(content)
        toc_lines: List[str] = []

        for item in headings:
            if item.level <= max_depth:
                indent = "  " * (item.level - 1)
                toc_lines.append(f"{indent}- [{item.title}](#{item.anchor})")

        return "\n".join(toc_lines)