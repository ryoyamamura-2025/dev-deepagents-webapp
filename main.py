"""FastAPI アプリケーション"""

from fastapi import FastAPI, Query
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from agent import agent
from stream import stream_agent_events
import asyncio
import json
from datetime import datetime

app = FastAPI(title="DeepAgents Monitor API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "DeepAgents Monitor API", "version": "1.0.0"}

@app.get("/stream")
async def stream_endpoint(
    message: str = Query(None, description="ユーザーメッセージ"),
    session_id: str = Query("default", description="セッションID"),
    mode: str = Query("live", description="live/record/replay"),
    recording: str = Query(None, description="録画ファイル名")
):
    """
    エージェント実行のSSEストリーミング
    
    モード:
    - live: 通常実行
    - record: 実行しながら録画
    - replay: 録画ファイルを再生
    """
    async def event_generator():
        try:
            async for event in stream_agent_events(
                agent,
                user_message=message or "",
                session_id=session_id,
                mode=mode,
                recording_file=recording
            ):
                yield f"data: {event.model_dump_json()}\n\n"
                await asyncio.sleep(0.01)
        except Exception as e:
            import traceback
            error_event = {
                "event_type": "error",
                "timestamp": datetime.now().isoformat(),
                "message": str(e),
                "traceback": traceback.format_exc()
            }
            yield f"data: {json.dumps(error_event)}\n\n"
    
    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        }
    )

@app.get("/files/{session_id}")
async def get_files(session_id: str):
    """ファイル一覧取得"""
    try:
        state = await agent.aget_state(
            {"configurable": {"thread_id": session_id}}
        )
        files = state.values.get("files", {})
        return {"files": files, "session_id": session_id}
    except Exception as e:
        return {"error": str(e), "files": {}}

@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)