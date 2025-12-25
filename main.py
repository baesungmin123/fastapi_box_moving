from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import asyncio
import json
from typing import Dict
import uvicorn

app = FastAPI()

# CORS 설정 (프론트엔드에서 API 호출 가능하도록)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 프로덕션에서는 특정 도메인으로 제한
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 속도 설정 요청 모델
class SpeedRequest(BaseModel):
    speed_kmh: float  # 시속 km/h

# Mesh 상태 관리
mesh_state: Dict = {
    "position": {
        "x": -10,
        "y": 0,
        "z": 0
    },
    "axis": "x",  # x:x축 , z: z축   
    "sign": "+" # +: 양수, -: 음수
}

@app.get("/")
async def root():
    return {"message": "FastAPI Mesh Position Server"}


@app.get("/move/{axis}/{sign}")
async def move(axis: str, sign: str):
    """Mesh의 이동 방향을 설정 (axis: x 또는 z, sign: + 또는 -)"""
    global mesh_state
    
    # 유효성 검사
    if axis not in ["x", "z"]:
        return {
            "error": "axis는 'x' 또는 'z'만 가능합니다",
            "axis": axis
        }
    
    if sign not in ["+", "-"]:
        return {
            "error": "sign은 '+' 또는 '-'만 가능합니다",
            "sign": sign
        }
    
    mesh_state["axis"] = axis
    mesh_state["sign"] = sign
    
    return {
        "message": f"이동 방향이 설정되었습니다: {axis}축, {sign}방향",
        "axis": mesh_state["axis"],
        "sign": mesh_state["sign"],
        "position": mesh_state["position"]
    }

async def generate_mesh_position():
    """Mesh 위치를 시뮬레이션하고 SSE로 스트리밍"""
    global mesh_state
    
    while True:

        if mesh_state["axis"] == "x" and mesh_state["sign"] == "+":
            mesh_state["position"]["x"] += 1
        elif mesh_state["axis"] == "x" and mesh_state["sign"] == "-":
            mesh_state["position"]["x"] -= 1
        elif mesh_state["axis"] == "z" and mesh_state["sign"] == "+":
            mesh_state["position"]["z"] += 1
        elif mesh_state["axis"] == "z" and mesh_state["sign"] == "-":
            mesh_state["position"]["z"] -= 1
        # SSE 형식으로 데이터 전송
        data = {
            "position": mesh_state["position"],
            "axis": mesh_state["axis"],
            "sign": mesh_state["sign"]
        }
        
        yield f"data: {json.dumps(data)}\n\n"
        await asyncio.sleep(0.016)  # 약 60 FPS (16ms)


@app.get("/api/mesh/position/stream")
async def stream_mesh_position():
    """Server-Sent Events (SSE)로 mesh 위치를 실시간 스트리밍"""
    return StreamingResponse(
        generate_mesh_position(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

