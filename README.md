# 偏好复盘手册 pref-playbook

**让 AI 助手少被同一件事纠正两次。**

一套与框架无关的「偏好卡 + 每周复盘」做法：把你对 AI 的纠正、改口、不满，提炼成带原话、正反例和适用范围的细则，放在 AI 每次开工前会读的地方。纯 Markdown + 一个校验脚本，Claude Code、Codex CLI、Cursor、任何能读文件的智能体都能用。

灵感来自 [fluxaster/preference-engineering](https://github.com/fluxaster/preference-engineering)（MIT）。它偏「自动化工具」，本项目偏「方法与清单」：补上了**分层存放、确认红线、行动不便用户的交互规范、长任务无人值守规则**等在真实高频使用中踩出来的经验。

## 为什么需要

- 会话一换，纠正就丢。
- 记忆系统常把一次性的要求写成永久规则（"这次只要一个"→"永远只给一个"）。
- 规则越堆越长，模型反而读不全。

## 核心做法（五条）

1. **一张卡一条规则**：用户原话、错的做法、对的做法、适用范围、不适用范围、来源日期。模板见 `templates/preference-card.md`。
2. **分层存放**：全局身份与硬性要求 → 一个短文件；"先问还是直接做" → 单独的审批清单；某主题/某工具 → 各自的文件。见 `docs/layers.md`。
3. **保留确定度**：用户说"通常"不写成"总是"；你推断的标「推断」；拿不准就存窄的那种读法。
4. **每周复盘一次**：扫一周对话里的纠正信号，改写已有卡而不是追加。提示词见 `prompts/weekly-review.md`。
5. **改写，不堆历史**：一张卡永远是当前版本，可在末尾写一句"之前是什么"。

## 快速开始

```bash
git clone <本仓库> && cd pref-playbook
cp -r templates ~/my-prefs        # 你的偏好库
python3 scripts/lint_cards.py ~/my-prefs   # 检查每张卡字段齐全
```

然后在你的智能体规则文件（如 `AGENTS.md`、`CLAUDE.md`）里加一句：

> 开工前读 `~/my-prefs/INDEX.md`，与当前任务相关的卡读全文；卡里写了"不适用"的场景不要套用。

每周把 `prompts/weekly-review.md` 交给 AI 跑一次（可设 cron / 定时任务）。

## 目录

| 路径 | 内容 |
|---|---|
| `docs/layers.md` | 分层存放：什么写哪里 |
| `docs/card-rules.md` | 写卡规范与常见错误 |
| `docs/lessons.md` | 实战经验清单（交互、确认、长任务、隐私） |
| `templates/` | 偏好卡、审批清单、索引模板 |
| `prompts/weekly-review.md` | 每周复盘提示词 |
| `examples/` | 三张示例卡 |
| `scripts/lint_cards.py` | 卡片字段校验 |

## 隐私

偏好库只放本地。复盘时对话内容会进入你所用模型的上下文。不要把密码、key、证件号写进卡片；`lint_cards.py` 会粗查常见密钥格式。

## 许可

MIT。
