"""エージェントストリーミングとイベント変換（公式準拠・pickle対応）"""

from typing import AsyncIterator, Literal, Any, Optional
from pydantic import BaseModel
from datetime import datetime
import pickle
from pathlib import Path

# ============================================
# イベントスキーマ
# ============================================

class BaseEvent(BaseModel):
    event_type: str
    timestamp: str
    agent_id: str
    agent_name: Optional[str] = None

class ThinkingEvent(BaseEvent):
    event_type: Literal["thinking"] = "thinking"
    content: str

class ToolCallEvent(BaseEvent):
    event_type: Literal["tool_call"] = "tool_call"
    tool_name: str
    tool_args: dict[str, Any]

class ToolResultEvent(BaseEvent):
    event_type: Literal["tool_result"] = "tool_result"
    tool_name: str
    display_message: Optional[str] = None

class TodoUpdateEvent(BaseEvent):
    event_type: Literal["todo_update"] = "todo_update"
    todos: list[dict[str, Any]]

class AgentStatusEvent(BaseEvent):
    event_type: Literal["agent_status"] = "agent_status"
    status: Literal["running", "completed", "waiting"]

# ============================================
# 録画・再生
# ============================================

RECORDINGS_DIR = Path("recordings")
RECORDINGS_DIR.mkdir(exist_ok=True)

def save_recording(data: list, filename: str):
    """録画データをpickleで保存"""
    filepath = RECORDINGS_DIR / filename
    with open(filepath, 'wb') as f:
        pickle.dump(data, f)
    print(f"Recording saved: {filepath}")

def load_recording(filename: str) -> list:
    """録画データをロード"""
    filepath = RECORDINGS_DIR / filename
    with open(filepath, 'rb') as f:
        return pickle.load(f)

# ============================================
# ストリーム処理
# ============================================

async def stream_agent_events(
    agent,
    user_message: str,
    session_id: str = "default",
    mode: Literal["live", "record", "replay"] = "live",
    recording_file: Optional[str] = None
) -> AsyncIterator[BaseEvent]:
    """
    エージェント実行をストリーミング（公式API準拠）
    
    Args:
        mode: "live"=通常実行, "record"=録画, "replay"=再生
        recording_file: 録画/再生ファイル名（.pkl）
    """
    
    # エージェント名キャッシュ（実行全体で共有）
    agent_names_cache = {}
    
    if mode == "replay":
        # 再生モード
        if not recording_file:
            raise ValueError("replay mode requires recording_file")
        
        recorded_data = load_recording(recording_file)
        print(f"Replaying {len(recorded_data)} events from {recording_file}")
        
        for namespace, stream_mode, data in recorded_data:
            async for event in _process_stream_data(
                namespace, stream_mode, data, agent_names_cache
            ):
                yield event
    
    else:
        # live または record モード
        config = {"configurable": {"thread_id": session_id}}
        recorded_data = [] if mode == "record" else None
        
        try:
            # 公式準拠: subgraphs=True なら (namespace, stream_mode, data)
            async for namespace, stream_mode, data in agent.astream(
                {"messages": [{"role": "user", "content": user_message}]},
                config=config,
                stream_mode=["updates", "messages"],
                subgraphs=True
            ):
                # 録画
                if mode == "record":
                    recorded_data.append((namespace, stream_mode, data))
                
                # イベント変換
                async for event in _process_stream_data(
                    namespace, stream_mode, data, agent_names_cache
                ):
                    yield event
        
        finally:
            # 録画保存
            if mode == "record" and recorded_data:
                if not recording_file:
                    recording_file = f"{session_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pkl"
                save_recording(recorded_data, recording_file)

async def _process_stream_data(
    namespace: tuple,
    stream_mode: str,
    data: Any,
    agent_names_cache: dict
) -> AsyncIterator[BaseEvent]:
    """
    ストリームデータをイベントに変換（公式API準拠）
    
    公式ドキュメント準拠:
    - messages mode: data = (token, metadata)
    - updates mode: data = dict[node_name, update]
    """
    
    agent_id = _get_agent_id(namespace)
    timestamp = datetime.now().isoformat()
    
    if stream_mode == "messages":
        # 公式: messagesモードは (token, metadata) のタプル
        token, metadata = data
        
        # agent_nameを取得してキャッシュ
        agent_name = metadata.get('lc_agent_name')
        if agent_name:
            agent_names_cache[agent_id] = agent_name
        
        # LLMトークン
        if hasattr(token, 'text') and token.text:  # content → text に変更
            yield ThinkingEvent(
                timestamp=timestamp,
                agent_id=agent_id,
                agent_name=agent_names_cache.get(agent_id),
                content=token.text  # ← token.text を使う
            )
        
        # ツール呼び出し（tool_call_chunks）
        if hasattr(token, 'tool_call_chunks') and token.tool_call_chunks:
            for chunk in token.tool_call_chunks:
                if chunk.get('name'):  # 最初のchunkに名前がある
                    yield ToolCallEvent(
                        timestamp=timestamp,
                        agent_id=agent_id,
                        agent_name=agent_names_cache.get(agent_id),
                        tool_name=chunk['name'],
                        tool_args={}  # ← 空辞書に修正（chunksでは完全な引数は取れない）
                    )
    
    elif stream_mode == "updates":
        # 公式: updatesモードはdict[node_name, update]
        # data.items()でノード名と更新内容を取得
        if not isinstance(data, dict):
            return
        
        for node_name, update in data.items():
            # TODO更新
            if isinstance(update, dict) and "todos" in update:
                yield TodoUpdateEvent(
                    timestamp=timestamp,
                    agent_id=agent_id,
                    agent_name=agent_names_cache.get(agent_id),
                    todos=update["todos"]
                )
            
            # ツール結果（messagesから取得）
            if isinstance(update, dict) and "messages" in update:
                messages = update["messages"]
                if not isinstance(messages, list):
                    messages = [messages]
                
                for msg in messages:
                    # ToolMessageの検出
                    msg_type = None
                    if hasattr(msg, 'type'):
                        msg_type = msg.type
                    elif isinstance(msg, dict):
                        msg_type = msg.get('type')
                    
                    if msg_type == 'tool':
                        tool_name = getattr(msg, 'name', None) or (msg.get('name') if isinstance(msg, dict) else 'unknown')
                        display_msg = _create_file_message(msg, tool_name)
                        
                        yield ToolResultEvent(
                            timestamp=timestamp,
                            agent_id=agent_id,
                            agent_name=agent_names_cache.get(agent_id),
                            tool_name=tool_name,
                            display_message=display_msg
                        )

def _get_agent_id(namespace: tuple) -> str:
    """namespaceからagent_idを生成"""
    if not namespace or namespace == ():
        return "main"
    # namespace例: ('node_2:abc123',)
    node_str = str(namespace[0])
    if ':' in node_str:
        task_id = node_str.split(':')[1]
        return f"sub_{task_id[:8]}"
    return f"sub_{node_str[:8]}"

def _create_file_message(msg, tool_name: str) -> Optional[str]:
    """ファイル操作のメッセージを生成"""
    file_ops = {
        "write_file": "を作成しました",
        "edit_file": "を編集しました",
        "read_file": "を読み込みました"
    }
    
    if tool_name not in file_ops:
        return None
    
    # ツールメッセージから引数を取得
    # tool_call_idに対応するAIMessageを探す必要があるが、
    # 簡略化のため、ツール名のみで判定
    file_path = "filename.txt"  # TODO: 実際の実装で抽出
    return f"{file_path} {file_ops[tool_name]}"