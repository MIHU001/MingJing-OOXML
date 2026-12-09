# AGENTS.md — “明镜” AIGC 演示文稿溯源检测系统工程规范

## 1. 项目定位与核心技术栈约束
- **项目名称**：明镜 (MingJing) — 基于 OOXML 结构指纹与多模态特征融合的 AIGC 演示文稿溯源检测系统
- **运行环境约束**：消费级端侧部署（至高适配 NVIDIA RTX 4060 8GB 消费级显卡，支持无独显环境自动无缝降级为 CPU 推理），单文档推理总耗时必须 **< 3.0 秒**，禁止引入重型大模型本地推理依赖。业务代码统一使用 `src.config.DEVICE` 选择推理设备。
- **核心技术栈**：
  - Python >= 3.10
  - OOXML 解析：`zipfile` (标准库) + `lxml`（禁止使用高级封装库掩盖底层 XML 节点细节）
  - 文本特征：`BAAI/bge-small-zh-v1.5`（CUDA / CPU 自动选择）
  - 视觉特征：LibreOffice Headless 渲染 + 轻量化 `CLIP` 视觉编码器
  - 分类与归因：`XGBoost` / `LightGBM` + `SHAP`
  - Web 服务：`FastAPI` + `Uvicorn` + 前端可视化大屏

---

## 2. 标准工程目录结构
所有代码与数据必须严格按以下目录落盘，禁止在根目录散落临时脚本：

```text
mingjing-aigc-detector/
├── AGENTS.md                   # 本规范文件（AI 编程助手最高行为准则）
├── PROGRESS.md                 # 项目进度、特征清单与评测指标同步看板
├── pyproject.toml              # 依赖管理与代码格式化配置 (ruff / pytest)
├── README.md                   # 项目说明与快速启动文档
├── data/                       # 数据目录（.gitignore 忽略原始大文件，仅保留结构占位）
│   ├── raw/                    # 原始采集样本（按类别分目录：human/ kimi/ gamma/ xunfei/）
│   ├── processed/              # 清洗后的标准入库样本及划分索引 (train.csv / test.csv)
│   ├── features/               # 提取后的结构化特征表 (.parquet / .csv)
│   └── metadata.csv            # 样本全量元数据登记台账
├── models/                     # 训练完成的模型权重与降维器序列化文件 (.json / .joblib)
├── scripts/                    # 独立运维与批处理脚本（如 check_dataset.py、batch_extract.py）
├── src/                        # 核心业务源码包
│   ├── __init__.py
│   ├── config.py               # 全局路径、类别映射、推理超时阈值配置
│   ├── ooxml_parser/           # 【核心壁垒】OOXML 底层结构指纹提取模块
│   │   ├── __init__.py
│   │   ├── extractor.py        # 内存级 zipfile + lxml 解析器与四大维度特征计算
│   │   ├── dom_metrics.py      # DOM 树最大深度与节点分布方差计算
│   │   ├── layout_metrics.py   # 文本框与图形边界框坐标对齐像素误差方差
│   │   └── meta_style.py       # core.xml/app.xml 元数据与样式系统冗余度分析
│   ├── multimodal/             # 轻量化多模态特征提取与融合模块
│   │   ├── __init__.py
│   │   ├── text_encoder.py     # BGE-small-zh-v1.5 句向量提取
│   │   ├── visual_renderer.py  # LibreOffice 无头模式后台导图与 CLIP 视觉特征提取
│   │   └── fusion.py           # 特征拼接与降维管线
│   ├── modeling/               # 分类训练与 SHAP 可解释性归因引擎
│   │   ├── __init__.py
│   │   ├── train.py            # XGBoost / LightGBM 多分类训练脚本
│   │   ├── predictor.py        # 单文档 <3s 轻量化推理封装
│   │   └── explainer.py        # SHAP 节点级归因与异常幻灯片页码/XML片段定位
│   └── api/                    # FastAPI 后端接口层
│       ├── __init__.py
│       ├── main.py             # FastAPI 应用入口与 CORS 配置
│       ├── schemas.py          # Pydantic 请求/响应数据结构定义
│       └── routes.py           # /api/v1/detect 检测接口与健康检查
└── tests/                      # 自动化单元测试套件
    ├── __init__.py
    ├── conftest.py             # 测试夹具（生成内存级模拟 .pptx 样本）
    ├── test_ooxml_parser.py    # XML 解析鲁棒性与特征计算单元测试
    ├── test_multimodal.py      # 文本与视觉特征维度校验测试
    └── test_api.py             # 接口响应时间 (<3s) 与返回结构测试
