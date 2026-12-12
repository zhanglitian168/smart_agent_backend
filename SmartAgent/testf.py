from fastapi import FastAPI, Path
from typing import Optional
from pydantic import BaseModel, Field

class detail(BaseModel):
    date: int
    name: str
    like: int
    subscription: int

app = FastAPI(
    title = "自媒体运营助手API",
    description = "萌创备赛项目",
    version = "0.1.0",
)

@app.get("/", summary = "根路径，用来自检")
async def root():
    return {"msg": "运营助手后端已启动"}

@app.get("/api/health", summary = "健康检查")
async def health():
    return {"code": 0, "msg": "ok", "data": {"status": "up"}}

@app.get("/api/videos", summary="视频列表（今天的假数据）")
async def list_videos():
    return {
        "code": 0,
        "msg": "ok",
        "data": {
            "total": 2,
            "items": [
                {"video_id": "v_1001", "caption": "秋冬第一支口红", "likes": 1203},
                {"video_id": "v_1002", "caption": "早八通勤妆", "likes": 870},
            ],
        },
    }

@app.get("/api/data/{id}")
async def get_data(id: int):
    return {
        "id": id,
        "title": f"这是第{id}份数据"
    }

@app.post("/api/detail")
async def see(data: detail):
    return data