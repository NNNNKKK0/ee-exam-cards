#!/usr/bin/env python3
"""校验 cards/ 下所有题型卡的格式。纯标准库，零依赖。

用法：
    python3 tools/validate_cards.py [仓库根目录]

校验内容：
- frontmatter 必填字段齐全：id, title, course, chapter, tags, difficulty
- id 唯一、为 kebab-case、且与文件名（不含 .md）一致
- course 在允许列表内，difficulty 在允许列表内
- 六个固定小节齐全且内容非空

全部通过时退出码为 0；有任何错误时逐卡打印原因并以退出码 1 结束。
"""

import re
import sys
from pathlib import Path

ALLOWED_COURSES = ["数字电子技术", "自动控制原理", "电机及拖动", "模拟电子技术", "PLC"]
ALLOWED_DIFFICULTIES = ["基础", "进阶", "提高"]
REQUIRED_FIELDS = ["id", "title", "course", "chapter", "tags", "difficulty"]
REQUIRED_SECTIONS = ["识别信号", "核心公式", "解题步骤", "易错点", "例题", "答案"]
SKIP_FILES = {"TEMPLATE.md", "INDEX.md"}
KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(text):
    """解析文件开头的 --- frontmatter，返回 (dict, 正文)；无 frontmatter 时返回 (None, 全文)。"""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    meta = {}
    for i in range(1, len(lines)):
        line = lines[i]
        if line.strip() == "---":
            return meta, "\n".join(lines[i + 1:])
        if ":" in line:
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
    return None, text


def parse_tags(value):
    """把 '[a, b]' 或 'a, b' 解析成列表。"""
    value = value.strip().strip("[]")
    if not value:
        return []
    return [t.strip().strip("'\"") for t in value.split(",") if t.strip()]


def parse_sections(body):
    """按 '## 标题' 切分正文，返回 {标题: 内容}。"""
    sections = {}
    current = None
    buf = []
    for line in body.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            if current is not None:
                sections[current] = "\n".join(buf).strip()
            current = m.group(1)
            buf = []
        elif current is not None:
            buf.append(line)
    if current is not None:
        sections[current] = "\n".join(buf).strip()
    return sections


def find_card_files(cards_dir):
    return sorted(
        p for p in Path(cards_dir).rglob("*.md") if p.name not in SKIP_FILES
    )


def validate_card(path):
    """校验单张卡，返回错误原因列表（空列表表示通过）。"""
    errors = []
    text = path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(text)
    if meta is None:
        return ["缺少 frontmatter（文件必须以 --- 开头）"]

    for field in REQUIRED_FIELDS:
        if not meta.get(field):
            errors.append(f"frontmatter 缺少必填字段：{field}")

    card_id = meta.get("id", "")
    if card_id:
        if not KEBAB_RE.match(card_id):
            errors.append(f"id 不是 kebab-case：{card_id}")
        if card_id != path.stem:
            errors.append(f"id（{card_id}）与文件名（{path.stem}）不一致")

    course = meta.get("course", "")
    if course and course not in ALLOWED_COURSES:
        errors.append(f"course 不在允许列表内：{course}（允许：{' / '.join(ALLOWED_COURSES)}）")

    difficulty = meta.get("difficulty", "")
    if difficulty and difficulty not in ALLOWED_DIFFICULTIES:
        errors.append(f"difficulty 不在允许列表内：{difficulty}（允许：{' / '.join(ALLOWED_DIFFICULTIES)}）")

    if meta.get("tags") is not None and not parse_tags(meta.get("tags", "")):
        errors.append("tags 为空，至少写一个标签")

    sections = parse_sections(body)
    for name in REQUIRED_SECTIONS:
        if name not in sections:
            errors.append(f"缺少固定小节：## {name}")
        elif not sections[name]:
            errors.append(f"小节内容为空：## {name}")

    return errors


def validate_cards(cards_dir):
    """校验 cards_dir 下所有卡，返回 [(Path, [错误...]), ...]。"""
    cards_dir = Path(cards_dir)
    results = []
    seen_ids = {}
    for path in find_card_files(cards_dir):
        errors = validate_card(path)
        meta, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
        card_id = (meta or {}).get("id", "")
        if card_id:
            if card_id in seen_ids:
                errors.append(f"id 重复：{card_id}（已用于 {seen_ids[card_id]}）")
            else:
                seen_ids[card_id] = path
        results.append((path, errors))
    return results


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    root = Path(argv[0]) if argv else Path(__file__).resolve().parent.parent
    cards_dir = root / "cards"
    if not cards_dir.is_dir():
        print(f"ERROR 找不到卡片目录：{cards_dir}")
        return 1

    results = validate_cards(cards_dir)
    if not results:
        print("ERROR cards/ 下没有任何卡片")
        return 1

    failed = 0
    for path, errors in results:
        rel = path.relative_to(root) if path.is_relative_to(root) else path
        if errors:
            failed += 1
            for err in errors:
                print(f"ERROR {rel}: {err}")
        else:
            print(f"OK    {rel}")

    print(f"\n共 {len(results)} 张卡，{len(results) - failed} 张通过，{failed} 张有错误。")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
