#!/usr/bin/env python3
"""生成卡片索引：cards/INDEX.md（按课程分组）和 docs/cards.json。纯标准库。

用法：
    python3 tools/build_index.py [仓库根目录]
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_cards import (  # noqa: E402
    ALLOWED_COURSES,
    find_card_files,
    parse_frontmatter,
    parse_tags,
)


def collect_cards(root):
    """读取所有卡的 frontmatter，返回按课程顺序、标题排序的字典列表。"""
    root = Path(root)
    cards = []
    for path in find_card_files(root / "cards"):
        meta, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
        if not meta:
            continue
        cards.append(
            {
                "id": meta.get("id", path.stem),
                "title": meta.get("title", path.stem),
                "course": meta.get("course", ""),
                "chapter": meta.get("chapter", ""),
                "tags": parse_tags(meta.get("tags", "")),
                "difficulty": meta.get("difficulty", ""),
                "path": path.relative_to(root).as_posix(),
            }
        )
    course_order = {name: i for i, name in enumerate(ALLOWED_COURSES)}
    cards.sort(key=lambda c: (course_order.get(c["course"], len(course_order)), c["title"]))
    return cards


def render_index_md(cards):
    lines = [
        "# 卡片索引",
        "",
        "> 本文件由 `python3 tools/build_index.py` 自动生成，请勿手动编辑。",
        f"> 当前共 {len(cards)} 张卡。",
        "",
    ]
    for course in ALLOWED_COURSES:
        group = [c for c in cards if c["course"] == course]
        lines.append(f"## {course}（{len(group)} 张）")
        lines.append("")
        if not group:
            lines.append("暂无卡片，欢迎贡献第一张！见 [CONTRIBUTING.md](../CONTRIBUTING.md)。")
            lines.append("")
            continue
        lines.append("| 题型卡 | 章节 | 难度 | 标签 |")
        lines.append("| --- | --- | --- | --- |")
        for c in group:
            # INDEX.md 位于 cards/ 下，链接去掉路径开头的 cards/
            link = c["path"][len("cards/"):] if c["path"].startswith("cards/") else c["path"]
            tags = "、".join(c["tags"])
            lines.append(f"| [{c['title']}]({link}) | {c['chapter']} | {c['difficulty']} | {tags} |")
        lines.append("")
    return "\n".join(lines)


def build_index(root):
    """生成 INDEX.md 和 cards.json，返回卡片列表。"""
    root = Path(root)
    cards = collect_cards(root)
    (root / "cards" / "INDEX.md").write_text(render_index_md(cards), encoding="utf-8")
    docs_dir = root / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)
    (docs_dir / "cards.json").write_text(
        json.dumps(cards, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return cards


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    root = Path(argv[0]) if argv else Path(__file__).resolve().parent.parent
    cards = build_index(root)
    print(f"已生成 cards/INDEX.md 和 docs/cards.json，共 {len(cards)} 张卡。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
