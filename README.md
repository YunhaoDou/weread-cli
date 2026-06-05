# weread-cli

> WeRead 命令行工具 + Python SDK。终端里查书架、统计、划线、搜索,或导出全部数据。

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)

## 它能做什么

```bash
weread bookshelf                # 看书架(默认表格)
weread bookshelf --format json  # JSON 输出,直接 pipe 给其他工具
weread stats --start 2026-05-01 # 查看一段时间的阅读统计
weread highlights --book 三体   # 查某本书的划线
weread search 投资              # 搜书
weread export                   # 导出全部 → Markdown(每本一个文件)
```

也是个 SDK,Python 里直接用:

```python
from weread_cli import WeReadClient

client = WeReadClient()
books = client.get_bookshelf(limit=20)
for b in books:
    print(b["title"], int(b["progress"] * 100), "%")
```

## 安装

```bash
pip install weread-cli
```

或源码:

```bash
git clone https://github.com/YunhaoDou/weread-cli.git
cd weread-cli
pip install -e .
```

## 配置

```bash
export WEREAD_API_KEY="wrk-your-api-key"
weread bookshelf
```

获取 API Key:见 [微信读书 Skill 介绍页](https://weread.qq.com/r/weread-skills),扫码登录得到 `wrk-...`。

## Mock 模式

不想用真实 key 也能试:

```bash
WEREAD_MOCK=1 weread bookshelf
WEREAD_MOCK=1 weread highlights
```

内置 8 本模拟书 + 6 条模拟划线 + 60 天模拟阅读统计,所有命令都跑得通。

## 命令清单

| 命令 | 功能 | 关键选项 |
|------|------|----------|
| `bookshelf` | 列出书架 | `--limit`, `--format` |
| `stats` | 阅读统计 | `--start`, `--end`, `--format` |
| `highlights` | 划线列表 | `--book`(过滤), `--limit`, `--format` |
| `search QUERY` | 搜索书 | `--limit`, `--format` |
| `export` | 导出全部 | `--out-dir`, `--format markdown/json` |

`--format` 通用支持 `table` / `json` / `csv` 三种。

## 导出格式举例

`weread export --format markdown` 会在 `weread-export/books/` 下生成每本书一个 .md:

```markdown
# 投资最重要的事

- 作者: 霍华德·马克斯
- 分类: 商业
- 进度: 95%
- 阅读时间: 540 分钟

## 划线

> 风险不是波动率,风险是永久亏损的可能性。
  — 第五章 · 2026-05-28
```

可以直接丢进 Obsidian / Notion / 任何 Markdown 知识库。

## 配合其他工具

```bash
# 转 JSON 后传给 jq
weread bookshelf --format json | jq '.[] | select(.progress > 0.95) | .title'

# 转 CSV 后存表
weread highlights --format csv > my-highlights.csv

# 导出 Markdown 后用 fd + grep 全文搜
weread export
fd .md weread-export/books | xargs grep -l "认知"
```

## 环境变量

| 变量 | 默认 | 说明 |
|------|------|------|
| `WEREAD_API_KEY` | — | `wrk-...` API key |
| `WEREAD_MOCK` | `0` | 设为 `1` 启用 mock |
| `WEREAD_AGENT_BASE` | `https://agent.weread.qq.com` | Agent Gateway URL |

## 许可

[MIT](LICENSE)
