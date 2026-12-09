"""明镜 FastAPI 入口。"""

from fastapi import FastAPI

from .routes import router

app = FastAPI(title="明镜")
app.include_router(router)
