"""tools/ 三个脚本的单元测试。运行：python3 -m unittest discover tests"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import build_index  # noqa: E402
import export_anki  # noqa: E402
import validate_cards  # noqa: E402

GOOD_CARD = """---
id: {card_id}
title: 测试题型卡
course: 数字电子技术
chapter: 测试章节
tags: [测试, 示例]
difficulty: 基础
---

## 识别信号

看到测试条件。

## 核心公式

$F=A+B$

## 解题步骤

1. 第一步。

## 易错点

- 别写错。

## 例题

原创例题。

## 答案

答案是 1。
"""


class CardRepoTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "cards" / "digital").mkdir(parents=True)
        (self.root / "docs").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def write_card(self, card_id, text=None, subdir="digital"):
        path = self.root / "cards" / subdir / f"{card_id}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text if text is not None else GOOD_CARD.format(card_id=card_id),
                        encoding="utf-8")
        return path


class TestValidateCards(CardRepoTestCase):
    def test_good_card_passes(self):
        self.write_card("good-card")
        results = validate_cards.validate_cards(self.root / "cards")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][1], [])

    def test_missing_section_fails(self):
        text = GOOD_CARD.format(card_id="bad-card").replace("## 易错点\n\n- 别写错。\n\n", "")
        self.write_card("bad-card", text)
        results = validate_cards.validate_cards(self.root / "cards")
        errors = results[0][1]
        self.assertTrue(any("易错点" in e for e in errors), errors)

    def test_empty_section_fails(self):
        text = GOOD_CARD.format(card_id="empty-card").replace("看到测试条件。", "")
        self.write_card("empty-card", text)
        results = validate_cards.validate_cards(self.root / "cards")
        self.assertTrue(any("为空" in e for e in results[0][1]))

    def test_duplicate_id_fails(self):
        self.write_card("dup-card", subdir="digital")
        self.write_card("dup-card", subdir="control")
        results = validate_cards.validate_cards(self.root / "cards")
        all_errors = [e for _, errors in results for e in errors]
        self.assertTrue(any("重复" in e for e in all_errors), all_errors)

    def test_id_must_match_filename(self):
        self.write_card("file-name", GOOD_CARD.format(card_id="other-id"))
        results = validate_cards.validate_cards(self.root / "cards")
        self.assertTrue(any("不一致" in e for e in results[0][1]))

    def test_unknown_course_fails(self):
        text = GOOD_CARD.format(card_id="course-card").replace("数字电子技术", "高等数学")
        self.write_card("course-card", text)
        results = validate_cards.validate_cards(self.root / "cards")
        self.assertTrue(any("course" in e for e in results[0][1]))

    def test_template_and_index_are_skipped(self):
        (self.root / "cards" / "TEMPLATE.md").write_text("随便写", encoding="utf-8")
        (self.root / "cards" / "INDEX.md").write_text("随便写", encoding="utf-8")
        self.write_card("only-card")
        results = validate_cards.validate_cards(self.root / "cards")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][1], [])


class TestBuildIndex(CardRepoTestCase):
    def test_build_index_outputs(self):
        self.write_card("good-card")
        cards = build_index.build_index(self.root)
        self.assertEqual(len(cards), 1)
        self.assertEqual(cards[0]["id"], "good-card")
        self.assertEqual(cards[0]["path"], "cards/digital/good-card.md")
        self.assertEqual(cards[0]["tags"], ["测试", "示例"])

        index_md = (self.root / "cards" / "INDEX.md").read_text(encoding="utf-8")
        self.assertIn("数字电子技术", index_md)
        self.assertIn("[测试题型卡](digital/good-card.md)", index_md)

        data = json.loads((self.root / "docs" / "cards.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["title"], "测试题型卡")
        self.assertEqual(data[0]["course"], "数字电子技术")


class TestExportAnki(CardRepoTestCase):
    def test_export_anki_tsv(self):
        self.write_card("good-card")
        out = self.root / "anki.tsv"
        count = export_anki.export_anki(self.root, out)
        self.assertEqual(count, 1)
        lines = out.read_text(encoding="utf-8").strip().splitlines()
        self.assertEqual(len(lines), 1)
        front, back = lines[0].split("\t")
        self.assertIn("数字电子技术", front)
        self.assertIn("识别信号", front)
        self.assertIn("核心公式", back)
        self.assertIn("答案", back)
        self.assertIn("<br>", front)


if __name__ == "__main__":
    unittest.main()
