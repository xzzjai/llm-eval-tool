# llm-eval-tool

> 基于 Python + DeepSeek API 的大模型问答质量自动化评测工具

![Python](https://img.shields.io/badge/Python-3.11-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![LLM](https://img.shields.io/badge/LLM-DeepSeek-FF6F00.svg)
![Status](https://img.shields.io/badge/status-WIP-yellow.svg)

---

## 📖 项目简介

针对国内主流大模型（DeepSeek、通义千问、GLM 等）回答质量参差不齐的问题，本工具搭建了一个**自动化评测平台**，通过批量调用大模型 API、收集回答、结构化存储，量化对比不同模型在多类业务场景下的实际表现，辅助下游业务做模型选型。

**适用场景**：

- 大模型应用上线前的质量评估
- 多模型横向对比选型
- 业务问答场景的回归测试
- Prompt 工程效果验证

---

## ✨ 核心功能

- 📥 **批量读取测试题库**：支持从 `.txt` 文件按行读取测试题，规模可任意扩展
- 🤖 **自动调用大模型 API**：封装 `ask_ai(question)` 函数，一行调用任意问题
- 💾 **结构化保存评测结果**：输出 JSON 格式，包含题目 ID、问题、AI 回答
- 📊 **实时进度展示**：终端显示 `[当前/总数]` 进度与答案预览
- 🔐 **安全的密钥管理**：通过 `.env` 文件管理 API Key，敏感信息不入 Git

---

## 🛠 技术栈

| 类别 | 技术 |
| --- | --- |
| 编程语言 | Python 3.11 |
| 大模型 | DeepSeek API（兼容 OpenAI SDK） |
| 核心依赖 | `openai`、`python-dotenv` |
| 数据格式 | JSON、UTF-8 文本 |
| 版本控制 | Git + GitHub |

---

## 📁 项目结构

```
llm-eval-tool/
├── 评测工具_v1.py        # 主程序：读题 → 调 AI → 存结果
├── 题库.txt              # 输入：测试题库，每行一道题
├── 测评结果.json         # 输出：评测结果（自动生成，可作为样例参考）
├── .env                  # API Key 配置（本地，已加入 .gitignore）
├── .env.example          # API Key 配置模板
├── requirements.txt      # 依赖清单
├── .gitignore            # Git 忽略规则
├── LICENSE               # MIT 许可证
└── README.md             # 项目说明
```

---

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/xzzjai/llm-eval-tool.git
cd llm-eval-tool
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置 API Key

在 [DeepSeek 开放平台](https://platform.deepseek.com/api_keys) 申请 API Key，然后复制 `.env.example` 为 `.env`：

```bash
cp .env.example .env
```

打开 `.env`，填入你的 Key：

```
DEEPSEEK_API_KEY=sk-your-deepseek-api-key-here
```

### 4. 编辑测试题库

在 `题库.txt` 中按行写入要评测的问题：

```
Python 是什么？
杭州有什么好吃的？
什么是 RAG？
Prompt 工程是什么？
软件测试要做什么？
```

### 5. 运行评测

```bash
python 评测工具_v1.py
```

---

## 📊 运行效果

**终端输出（实时进度 + 答案预览）：**

```
📋 读到 5 道题

[1/5] ❓ Python 是什么？
       🤖 Python 是一种**高级的、解释型的、通用的编程语言**...
[2/5] ❓ 杭州有什么好吃的？
       🤖 杭州的美食融合了江南的细腻与杭帮菜的清雅，口味偏鲜甜...
[3/5] ❓ 什么是 RAG？
       🤖 RAG 是 **检索增强生成（Retrieval-Augmented Generation）**...
[4/5] ❓ Prompt 工程是什么？
       🤖 这是一个很好的问题。Prompt 工程（提示工程）...
[5/5] ❓ 软件测试要做什么？
       🤖 这是一个非常核心的问题。软件测试的核心目标就是...

✅ 完成！结果已存到测评结果.json
📊 一共调用了 AI 5 次
```

**输出文件 `测评结果.json` 样例：**

```json
[
  {
    "id": 1,
    "question": "Python 是什么？",
    "answer": "Python 是一种**高级的、解释型的、面向对象的通用编程语言**..."
  },
  {
    "id": 2,
    "question": "杭州有什么好吃的？",
    "answer": "杭州作为美食天堂，既有精致典雅的杭帮菜..."
  }
]
```

---

## 🎯 后续规划（Roadmap）

- [ ] ⏱ 加入响应时长统计，评估各模型的接口延迟
- [ ] 💰 统计 Token 消耗，量化评测成本
- [ ] 🆚 支持多模型横向对比（DeepSeek vs 通义千问 vs GLM）
- [ ] 📊 自动评分指标（准确率、幻觉率、安全性）
- [ ] 📈 导出 Excel 评测报告（基于 pandas）
- [ ] 🔁 并发请求 + 失败重试
- [ ] 🧪 添加 pytest 自动化测试用例

---

## 👤 关于作者

**Zero (xzzjai)** — 2026 届计算机科学与技术本科应届生，目标方向：**大模型评测 / AI 测试工程师**。

- 🔗 GitHub: [@xzzjai](https://github.com/xzzjai)
- ✉️ Email: 3102453413@qq.com

---

## 📄 许可证

本项目基于 [MIT License](LICENSE) 开源。
