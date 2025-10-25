import json, os
from json import JSONDecodeError

MEMORY_FILE = "memory/chat_history.json"

def load_memory():
    # 파일이 없으면 폴더/파일 생성 후 빈 리스트 반환
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)
    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            f.write("[]")
        return []

    # 파일이 있는데 0바이트(빈 파일)면 초기화
    if os.path.getsize(MEMORY_FILE) == 0:
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            f.write("[]")
        return []

    # 손상된 JSON 대비: 실패 시 백업을 남기고 초기화
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except JSONDecodeError:
        # 백업 파일 남김
        backup = MEMORY_FILE + ".bak"
        try:
            os.replace(MEMORY_FILE, backup)  # 기존 손상 파일을 .bak로 이동
        except Exception:
            pass
        # 새로 초기화
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            f.write("[]")
        return []
def save_memory(history):
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)
    tmp = MEMORY_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)
    os.replace(tmp, MEMORY_FILE)  # 윈도우/리눅스 모두 안전한 원자적 교체
