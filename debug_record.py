# debug_recording.py
import pickle
from pathlib import Path

def inspect_recording(filename: str):
    """録画ファイルの中身を調査"""
    filepath = Path("recordings") / filename
    
    with open(filepath, 'rb') as f:
        data = pickle.load(f)
    
    print(f"Total events: {len(data)}\n")
    
    for i, (namespace, stream_mode, chunk) in enumerate(data):
        print(f"=== Event {i} ===")
        print(f"Namespace: {namespace}")
        print(f"Stream mode: {stream_mode}")
        print(f"Data type: {type(chunk)}")
        print(f"Data: {chunk}")
        print()
        
        if i >= 100:  # 最初の5つだけ表示
            print("... (続きは省略)")
            break

if __name__ == "__main__":
    inspect_recording("test2.pkl")