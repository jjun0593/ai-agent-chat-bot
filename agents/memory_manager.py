import json, os
from json import JSONDecodeError

MEMORY_FILE = "memory/chat_history.json"

def load_memory():
    # 1) 메모리 파일이 들어갈 폴더가 없다면 만든다.
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)

    # 2) 파일이 없다면 새로 만들고 빈 리스트([])를 기록 후 즉시 반환
    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            f.write("[]")  # JSON에서 빈 리스트
        return []

    # 3) 파일은 있지만 내용이 0바이트(빈 파일)이면 초기화하고 반환
    if os.path.getsize(MEMORY_FILE) == 0:
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            f.write("[]")
        return []

    # 4) 정상 파일이면 JSON으로 읽어보되, 깨져 있으면(디코드 오류) 복구
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)  # JSON → 파이썬 객체(보통 list[dict])
    except JSONDecodeError:
        # 4-1) 손상된 파일을 .bak로 백업(이름 변경)해두고
        backup = MEMORY_FILE + ".bak"
        try:
            os.replace(MEMORY_FILE, backup)
        except Exception:
            pass
        # 4-2) 원본은 빈 리스트로 초기화한 새 파일로 교체
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            f.write("[]")
        return []


def save_memory(history):
    # 5) 저장 폴더가 없다면 만든다.
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)

    # 6) 임시 파일에 먼저 모두 쓴 다음
    tmp = MEMORY_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

    # 7) 임시 파일을 원본 파일 이름으로 원자적으로 교체
    os.replace(tmp, MEMORY_FILE)

