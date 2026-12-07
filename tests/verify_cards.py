#!/usr/bin/env python3
"""校验 make-knowledge-cards 的输出：卡片数量、字段完整、引文可溯源。

用法：
    python tests/verify_cards.py tests/inputs/01-popular-science.md tests/outputs/01-popular-science-cards.md
"""

import re
import sys
from pathlib import Path

CARD_HEADING = re.compile(r"^### (?:卡片|Card)\s*(\d+)", re.M)
FIELD = re.compile(r"^-\s\*\*(.+?)\*\*[：:]\s*(.+)$", re.M)
QUOTED = re.compile(r'"([^"]{2,120})"|“([^”]{2,120})”|`([^`]{2,120})`')


def normalize(text):
    return re.sub(r"[\s`]", "", text)


def parse_cards(text):
    starts = [m.start() for m in CARD_HEADING.finditer(text)]
    cards = []
    for i, start in enumerate(starts):
        end = starts[i + 1] if i + 1 < len(starts) else len(text)
        block = text[start:end]
        fields = {name.strip(): value.strip() for name, value in FIELD.findall(block)}
        cards.append({"title": block.splitlines()[0], "fields": fields})
    return cards


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 1

    source = normalize(Path(sys.argv[1]).read_text(encoding="utf-8"))
    output = Path(sys.argv[2]).read_text(encoding="utf-8")
    cards = parse_cards(output)

    problems = []
    keys = set()

    if not 1 <= len(cards) <= 8:
        problems.append(f"卡片数量 {len(cards)} 超出 1-8 的合理区间")

    for index, card in enumerate(cards, 1):
        point = next((v for k, v in card["fields"].items() if k in ("要点", "Key point")), "")
        quote = next((v for k, v in card["fields"].items() if k in ("原文依据", "Source")), "")

        if not point:
            problems.append(f"卡片 {index}: 缺少要点")
        if not quote:
            problems.append(f"卡片 {index}: 缺少原文依据")

        if point:
            if normalize(point) in keys:
                problems.append(f"卡片 {index}: 要点与其他卡片重复")
            keys.add(normalize(point))

        if quote:
            spans = [a or b or c for a, b, c in QUOTED.findall(quote)]
            if not spans:
                problems.append(f"卡片 {index}: 原文依据未加引号，无法校验")
            for span in spans:
                if normalize(span) not in source:
                    problems.append(f"卡片 {index}: 引文在原文中找不到 -> {span}")

    print(f"卡片数: {len(cards)}")
    if problems:
        print("校验未通过:")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print("校验通过: 数量合规, 字段完整, 引文均可溯源")
    return 0


if __name__ == "__main__":
    sys.exit(main())
