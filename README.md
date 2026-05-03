# 减脂 AI 助手

这是一个基于 Python、OpenAI API 和 Streamlit 构建的 AI 减脂助手项目。

## 功能

- 多轮聊天
- 根据用户信息分析长胖原因
- 生成三餐饮食安排
- 使用 JSON 结构化 AI 输出
- 自动解析 AI 返回结果
- 支持下载分析报告
- 支持清空聊天记录

## 项目结构

```text
ai_project/
├── app.py
├── ai_client.py
├── memory.py
├── messages.json
├── .env
├── .gitignore
└── README.md

文件说明
app.py：Streamlit 网页界面，负责用户交互和结果展示
ai_client.py：负责调用 OpenAI API
memory.py：负责读取和保存聊天记录
messages.json：保存本地聊天历史
.env：保存 API Key，不上传 GitHub
.gitignore：设置不需要上传的文件
如何运行

安装依赖：

pip install -r requirements.txt

运行项目：

streamlit run app.py
环境变量

在项目根目录创建 .env 文件：

OPENAI_API_KEY=你的API_KEY
当前状态

这是项目的第一个版本，已完成基础聊天、原因分析、饮食安排和报告下载功能。