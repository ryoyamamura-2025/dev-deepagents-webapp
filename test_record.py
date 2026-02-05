# test_recording.py
import asyncio
from agent import agent
from stream import stream_agent_events

async def test_record():
    """録画テスト"""
    print("録画開始...")
    
    events = []
    try:
        async for event in stream_agent_events(
            agent=agent,
            user_message="簡単なテスト",
            session_id="test",
            mode="record",
            recording_file="test1.pkl"
        ):
            print(f"Event: {event.event_type}")
            events.append(event)
    except Exception as e:
        print(f"エラー: {e}")
        import traceback
        traceback.print_exc()
    
    print(f"\n合計イベント数: {len(events)}")
    
    # ファイル確認
    from pathlib import Path
    filepath = Path("recordings/test1.pkl")
    if filepath.exists():
        print(f"✅ 録画ファイル作成成功: {filepath}")
        print(f"ファイルサイズ: {filepath.stat().st_size} bytes")
    else:
        print(f"❌ 録画ファイルが見つかりません")

if __name__ == "__main__":
    asyncio.run(test_record())