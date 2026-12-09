"""明镜项目路径与检测配置。"""

from pathlib import Path

try:
    import torch
except ModuleNotFoundError as exc:
    if exc.name != "torch":
        raise
    DEVICE = "cpu"
else:
    DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
FEATURES_DIR = DATA_DIR / "features"
METADATA_PATH = DATA_DIR / "metadata.csv"
MODELS_DIR = PROJECT_ROOT / "models"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"

LABEL_MAP = {0: "human", 1: "kimi", 2: "gamma", 3: "xunfei"}
MAX_INFERENCE_SECONDS = 3.0

# 用于在生成器元数据中筛查 PDF 转演示文稿的线索，英文按小写匹配。
PDF_POLLUTION_KEYWORDS = [
    "pdf2ppt",
    "pdf to ppt",
    "pdf to powerpoint",
    "pdf转ppt",
    "pdf转powerpoint",
]
