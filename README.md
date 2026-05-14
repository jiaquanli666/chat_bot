# ChatBot — AI 智能知识助手

基于 RAG（检索增强生成）架构的智能问答系统，融合语义向量检索与关键词匹配，为大语言模型提供精准的知识库支撑。面向游戏攻略场景设计，支持多轮对话、流式输出和知识库管理。

## 技术栈

| 层级 | 技术 |
|---|---|
| 前端 | Vue 3 + Tailwind CSS（SPA，由 FastAPI 托管） |
| 后端 | FastAPI + Uvicorn（异步 REST API） |
| 大模型 | DeepSeek Chat API（通过 LangChain 调用） |
| 向量嵌入 | 通义千问 DashScope Embeddings（text-embedding-v4） |
| 向量数据库 | Milvus（Dense 语义检索） |
| 稀疏检索 | BM25 + jieba 分词 |
| 融合排序 | RRF（Reciprocal Rank Fusion）倒数秩融合 |
| 语义分割 | LangChain SemanticChunker |
| 关系数据库 | MySQL（SQLAlchemy Async，用户/会话/消息） |
| 知识库管理 | Streamlit（文件上传） |
| 包管理 | uv |

## 项目结构

```
chat_bot/
├── app/
│   ├── api/
│   │   └── api_service.py        # FastAPI 主入口，认证/会话/聊天接口
│   ├── core/
│   │   ├── rag.py                # RAG 服务，LangChain 执行链
│   │   ├── vector_stores.py      # Milvus + BM25 + RRF 混合检索
│   │   ├── knowledge_base.py     # 知识库管理，语义分割与入库
│   │   ├── prompts.py            # 提示词模板（RAG/标题/摘要）
│   │   ├── config_data.py        # 环境变量配置
│   │   ├── logger.py             # 日志系统
│   │   └── app_file_uploader.py  # Streamlit 知识库上传界面
│   ├── models/
│   │   └── models.py             # SQLAlchemy 数据模型
│   └── utils/
│       └── file_history_store.py # 对话历史持久化（LangChain 集成）
├── html/
│   └── index.html                # Vue 3 前端（登录/对话/侧边栏）
├── database/                     # BM25 语料 & MD5 去重记录
├── logs/                         # 日志文件
├── pyproject.toml                # 项目配置与依赖
├── .env.example                  # 环境变量模板
└── .gitignore
```

## 快速开始

### 1. 环境要求

- Python >= 3.12, < 3.14
- [uv](https://docs.astral.sh/uv/)（Python 包管理器）
- MySQL 8.0+
- Milvus 2.6+（可使用 [Milvus Lite](https://milvus.io/docs/milvus_lite.md) 本地运行）

### 2. 安装依赖

```bash
# 克隆项目
git clone <your-repo-url>
cd chat_bot

# 安装依赖（uv 会自动创建虚拟环境）
uv sync
```

### 3. 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env` 填入你的 API Key 和数据库连接信息：

```env
# 必填
DASHSCOPE_API_KEY=your_dashscope_api_key
DEEPSEEK_API_KEY=your_deepseek_api_key

# 数据库（需提前创建 chat_bot 库）
ASYNC_DATABASE_URL=mysql+aiomysql://root:password@localhost:3306/chat_bot?charset=utf8mb4

# 以下有默认值，可按需修改
MILVUS_URI=http://localhost:19530
```

### 4. 初始化数据库

```bash
# 在 MySQL 中创建数据库
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS chat_bot CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

启动 FastAPI 服务后，表会自动创建（`api_service.py` 的 `startup` 事件）。

### 5. 启动服务

```bash
# 方式一：直接运行
uv run python -m app.api.api_service

# 方式二：通过 uvicorn（支持热重载）
uv run uvicorn app.api.api_service:app --host 0.0.0.0 --port 8000 --reload
```

启动后访问：

| 地址 | 功能 |
|---|---|
| `http://localhost:8000/html/index.html` | 对话前端 |
| `http://localhost:8000/docs` | Swagger API 文档 |

### 6. 上传知识库（可选）

```bash
uv run streamlit run app/core/app_file_uploader.py
```

在浏览器中上传 `.txt` 文件，系统会自动进行语义分割、向量化并存入 Milvus。

## API 概览

所有接口（除注册/登录外）均需通过 Cookie `session_id` 鉴权。

| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/auth/register?username=&password=` | 用户注册 |
| POST | `/auth/login?username=&password=` | 用户登录，成功后 Set-Cookie |
| POST | `/sessions` | 创建新对话，返回 `session_id` |
| GET | `/sessions` | 获取当前用户对话列表 |
| GET | `/chat/{session_uuid}` | 获取对话历史消息 |
| POST | `/chat` | 发送消息，请求体 `{"session_uuid":"...", "input_text":"..."}`，SSE 流式响应 |
| DELETE | `/delete/{session_uuid}` | 删除对话（级联删除消息） |

## 核心工作流

```
用户提问 → 混合检索（Milvus语义 + BM25关键词）
         → RRF 倒数秩融合排序
         → 拼接检索上下文与对话历史
         → DeepSeek 流式生成回答
         → 自动生成标题 & 摘要并写入 MySQL
```

## 实机演示图片
### 1. 知识库更新服务
   [![zhi-shi-ku-geng-xin-fu-wu.png](https://i.postimg.cc/rpj2tZR0/zhi-shi-ku-geng-xin-fu-wu.png)](https://postimg.cc/R3WDkRR4)
### 2. 登陆界面
   [![deng-lu-jie-mian.png](https://i.postimg.cc/1tYxvgHt/deng-lu-jie-mian.png)](https://postimg.cc/JDJdnzSV)
### 3. 对话界面
   [![dui-hua-jie-mian.png](https://i.postimg.cc/WzDBC2WC/dui-hua-jie-mian.png)](https://postimg.cc/jnb3Jrr4)

## 许可

MIT License
