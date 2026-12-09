# 明镜

基于 OOXML 结构指纹与多模态特征的 AIGC 演示文稿溯源检测系统。当前工程骨架提供健康检查接口。

## 本地启动

在项目根目录使用 Python 3.10 或更高版本的虚拟环境，运行以下命令安装含开发工具的依赖并启动服务。

```shell
python -m pip install -e ".[dev]"
python -m uvicorn src.api.main:app
```

访问 [健康检查](http://127.0.0.1:8000/health) 可查看响应 `{"status":"ok"}`。运行 `python -m pytest` 执行测试。

## 验证推理设备

使用 NVIDIA 显卡时，先在项目虚拟环境安装与驱动兼容的 CUDA 版 PyTorch。再运行以下命令安装验证依赖并检查两个编码器。无可用 CUDA 时，脚本自动使用 CPU。

```shell
python -m pip install -e ".[models]"
python -m scripts.test_models_device
```

首次运行会从 `https://hf-mirror.com` 下载模型并缓存。脚本分别报告 BGE 对一条文本、CLIP 对一张图片的输出维度和前向耗时。单文档 3 秒指标需随完整检测管线另行评测。
