# 电气自动化期末题型卡（ee-exam-cards）

一个结构化的**题型卡片库**，覆盖电气工程及其自动化、自动化等专业本科核心课程：

- 数字电子技术
- 自动控制原理
- 电机及拖动
- 模拟电子技术
- PLC

每张卡是一个 Markdown 文件，固定包含六个小节：**识别信号、核心公式、解题步骤、易错点、例题、答案**。目标不是堆资料，而是把每一类期末题压缩成一张「看到题目就知道怎么下手」的卡。

## 为什么做这个

期末复习时最难的往往不是公式记不住，而是：

1. 看到题目认不出它属于哪类题型；
2. 知道公式，但步骤顺序、符号约定（上划线、低有效、触发边沿）一错全错；
3. 网上搜到的解析要么抄教材、要么数值没人验算过。

所以这里每张卡都要求：例题原创、数值验算、易错点写明。卡片是结构化文本，可以被程序校验、生成索引、导出 Anki、渲染成图片卡，一份内容多处使用。

## 卡片索引

完整索引见 [cards/INDEX.md](cards/INDEX.md)（由脚本自动生成）。当前示例卡：

| 课程 | 题型卡 | 难度 |
| --- | --- | --- |
| 数字电子技术 | [卡诺图化简逻辑函数](cards/digital/karnaugh-simplification.md) | 基础 |
| 数字电子技术 | [74LS161 反馈清零法构成九进制计数器](cards/digital/74ls161-mod9-counter.md) | 进阶 |
| 数字电子技术 | [555 定时器构成多谐振荡器](cards/digital/555-astable.md) | 基础 |
| 自动控制原理 | [劳斯判据判断稳定性与参数范围](cards/control/routh-stability.md) | 基础 |
| 电机及拖动 | [异步电动机同步转速与转差率](cards/motor/induction-motor-slip.md) | 基础 |

## 本地运行

只需要 Python 3.9+，全部脚本只用标准库，无需安装依赖。

```bash
# 校验所有卡片（格式、必填字段、id 唯一、六个小节齐全）
python3 tools/validate_cards.py

# 生成卡片索引 cards/INDEX.md 和网站数据 docs/cards.json
python3 tools/build_index.py

# 导出 Anki 牌组文件 anki.tsv（在 Anki 中选择「文件 → 导入」）
python3 tools/export_anki.py

# 运行单元测试
python3 -m unittest discover tests

# 本地预览网站（docs/index.html 需要通过 http 读取 cards.json，不能直接双击打开）
python3 -m http.server 8000
# 然后浏览器打开 http://localhost:8000/docs/
```

## 如何贡献

**一人加一张卡，就是一个 PR。** 这是本项目最重要的规则：贡献门槛压到最低。

1. 复制 [cards/TEMPLATE.md](cards/TEMPLATE.md) 到对应课程目录，改名为题型的英文 kebab-case 名称；
2. 填写 frontmatter 和六个固定小节，例题必须原创，数值必须自己验算；
3. 本地运行 `python3 tools/validate_cards.py` 通过后提交 PR。

详细规范见 [CONTRIBUTING.md](CONTRIBUTING.md)。你加的卡会署你的 GitHub 账号，索引和网站会自动收录。

## 路线图

- [x] 仓库骨架：卡片模板、校验脚本、索引生成、Anki 导出、静态网站
- [ ] **20 张卡**：五门课程各补齐高频题型（数电时序电路、模电运放、自控根轨迹/频域、电机启动调速、PLC 基本指令）
- [ ] **网站**：卡片正文在线阅读、按课程/难度/标签筛选、全文搜索
- [ ] **Anki**：按课程拆分牌组、公式渲染优化、牌组一键下载
- [ ] **图片卡渲染**：把卡片渲染成适合手机保存和转发的图片（期末季传播）

## 许可

- 代码（`tools/`、`tests/`、`docs/` 等）：[MIT](LICENSE)
- 卡片内容（`cards/` 下的题型卡）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)，转载请注明出处与贡献者。
