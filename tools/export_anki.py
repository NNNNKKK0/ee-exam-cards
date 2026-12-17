#!/usr/bin/env python3
"""把题型卡导出为 Anki 可导入的 anki.tsv。纯标准库。

正面 = 课程 + 题型 + 识别信号
背面 = 核心公式 + 解题步骤 + 答案

用法：
    python3 tools/export_anki.py [仓库根目录] [输出文件]

在 Anki 中选择「文件 → 导入」，选中 anki.tsv 即可（字段分隔符为制表符）。
"""

import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_index import collect_cards  # noqa: E402
from validate_cards import parse_frontmatter, parse_sections  # noqa: E402


def to_anki_field(text):
    """清理制表符、转义 HTML、换行转 <br>。"""
    text = text.replace("\t", " ").strip()
    text = html.escape(text)
    return text.replace("\r\n", "\n").replace("\n", "<br>")


def card_to_row(root, card):
    path = Path(root) / card["path"]
    _, body = parse_frontmatter(path.read_text(encoding="utf-8"))
    sections = parse_sections(body)

    front = "[%s] %s\n\n识别信号：\n%s" % (
        card["course"],
        card["title"],
        sections.get("识别信号", ""),
    )
    back = "\n\n".join(
        "%s：\n%s" % (name, sections.get(name, ""))
        for name in ("核心公式", "解题步骤", "答案")
    )
    return to_anki_field(front), to_anki_field(back)


def export_anki(root, out_path=None):
    """导出 anki.tsv，返回导出的卡片数。"""
    root = Path(root)
    out_path = Path(out_path) if out_path else root / "anki.tsv"
    cards = collect_cards(root)
    rows = ["\t".join(card_to_row(root, card)) for card in cards]
    out_path.write_text("\n".join(rows) + ("\n" if rows else ""), encoding="utf-8")
    return len(cards)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    root = Path(argv[0]) if argv else Path(__file__).resolve().parent.parent
    out_path = Path(argv[1]) if len(argv) > 1 else root / "anki.tsv"
    count = export_anki(root, out_path)
    print("已导出 %d 张卡到 %s，在 Anki 中选择「文件 → 导入」即可。" % (count, out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
