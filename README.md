# Agent Toolbox

一个能用中文和英文检索的小目录。输入“画流程图”或“CSV 去重”，查看匹配的工具、理由和注意事项。内置六条虚构记录，无需账号、联网或安装实际工具。

**[免费下载 v0.1.1](https://github.com/wubingshuazi/agent-toolbox/releases/download/v0.1.1/agent-toolbox-0.1.1.zip)**　·　[全部版本](https://github.com/wubingshuazi/agent-toolbox/releases)　·　[反馈问题](https://github.com/wubingshuazi/agent-toolbox/issues)　·　[AGPL-3.0-only](LICENSE)

原版由 [wubingshuazi](https://github.com/wubingshuazi/agent-toolbox) 免费提供。使用这些功能无需向本项目购买激活码、订阅或专属账号。付费安装、培训和技术支持可以单独存在。核对版本时请以本仓库发布页的文件和校验值为准。

## 快速体验

使用 Python 3.10 及以上。Windows 可双击 `demo.cmd`，或在解压目录中运行以下命令。若只有 Python 启动器，将 `python` 换成 `py -3`。

```console
python -B -m agent_toolbox demo
python -B -m agent_toolbox search "读书笔记"
python -B -m agent_toolbox search "CSV 去重" --limit 2
python -B -m agent_toolbox list
python -B -m agent_toolbox show flow-map
python -B -m unittest discover -s tests -v
```

## 建立自己的清单

复制 `example.json`，按原有结构填写自己的条目。登记时仅写入你指定的新 JSON 文件。下例生成的 my.local.json 由你保管，已经存在就换一个新名字。

```console
python -B -m agent_toolbox register example.json --output my.local.json
python -B -m agent_toolbox check --catalog my.local.json
python -B -m agent_toolbox search "书目排序" --catalog my.local.json
```

以后追加条目可用 `register second.json --catalog my.local.json --output next.local.json`，原清单保持不变。清单是一个 JSON 数组，支持空数组，最多 2000 项、2 MB。只在本机保存自己的清单。

| 字段 | 说明 |
| --- | --- |
| id、name、version | 唯一的短标识、名称和版本 |
| category、terms | 分类和检索词，中文词组可用竖线隔开 |
| url、entry | 公开说明页和相对入口标签，均仅作展示 |
| example、note | 示例参数和注意事项。不要写入密钥、账号或私人路径 |

## Python 接口

```python
from agent_toolbox import load_catalog, search
print(search(load_catalog(), "流程图", limit=2))
```

按名称或标识完全匹配、完整短语包含、词与相邻汉字匹配的优先级排序。同分按 id 排序。分数只说明文本相关性。登记成功不代表软件可信或已安装，工具不会打开链接、下载文件或执行命令。

## 使用、修改和再分发

欢迎学习、改进和商业使用。项目采用 **GNU AGPL 第 3 版（仅此版本）**。请阅读 [完整许可证](LICENSE) 和 [来源、署名及第 7 条说明](NOTICE.md)。

- 重新分发应保留适用的版权和许可声明。交付修改版时标明修改及日期，并按同一许可提供受覆盖的作品。交付目标代码时按第 6 条提供对应源码。
- 如果修改后的程序支持用户通过网络远程交互，须按第 13 条向这些用户显著提供免费取得该版本对应源码的途径。
- 可提交问题和改进建议。请只附最小虚构样例，先去掉个人路径、聊天、密钥和真实工作资料。

Copyright (C) 2026 wubingshuazi. GNU AGPL version 3 only. See [NOTICE.md](NOTICE.md) for section 7 terms. No warranty.
