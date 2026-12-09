# 明镜

基于 OOXML 结构指纹与多模态特征的 AIGC 演示文稿溯源检测系统。当前工程骨架提供健康检查接口。

## 本地启动

在项目根目录使用 Python 3.10 或更高版本的虚拟环境，运行以下命令安装含开发工具的依赖并启动服务。

```shell
python -m pip install -e ".[dev]"
python -m uvicorn src.api.main:app
```

访问 [健康检查](http://127.0.0.1:8000/health) 可查看响应 `{"status":"ok"}`。运行 `python -m pytest` 执行测试。
