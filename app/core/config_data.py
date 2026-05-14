import os
from dotenv import load_dotenv

# 加载项目根目录的 .env 文件
_project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load_dotenv(os.path.join(_project_root, ".env"))


def _env(key, default=None):
    """读取环境变量，不存在时返回默认值"""
    return os.environ.get(key, default)


# ===== API Keys =====
DASHSCOPE_API_KEY = _env("DASHSCOPE_API_KEY")
DEEPSEEK_API_KEY = _env("DEEPSEEK_API_KEY")

# ===== Model Config =====
DEEPSEEK_BASE_URL = _env("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
DEEPSEEK_CHAT_MODEL = _env("DEEPSEEK_CHAT_MODEL", "deepseek-chat")
EMBEDDINGS_MODEL = _env("EMBEDDINGS_MODEL", "text-embedding-v4")

# ===== Milvus =====
MILVUS_URI = _env("MILVUS_URI", "http://localhost:19530")
COLLECTION_NAME = _env("COLLECTION_NAME", "rag_collection")

# ===== MySQL =====
ASYNC_DATABASE_URL = _env("ASYNC_DATABASE_URL")

# ===== Auth =====
SALT_SUFFIX = _env("SALT_SUFFIX", "MYRAG")

# ===== CORS =====
ALLOWED_ORIGINS = _env("ALLOWED_ORIGINS", "http://localhost:8000,http://127.0.0.1:8000,http://localhost:5173")

# ===== 基础路径配置 =====
md5_path = "./database/md5.text"

# ===== 语义分割配置 =====
BREAKPOINT_TYPE = "percentile"
BUFFER_SIZE = 1

# ===== 混合检索与召回配置 =====
BM25_CORPUS_PATH = "./database/bm25_corpus.pkl"
SIMILARITY_THRESHOLD = 3
DENSE_WEIGHT = 0.7
SPARSE_WEIGHT = 0.3

# ===== 文本限制 =====
MAX_SPLIT_CHAR_NUMBER = 1000
