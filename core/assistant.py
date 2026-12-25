"""Coordinates UAI chat, tools, and memory."""
from .database import UDatabase
from .llm import ULLMBaseline
from .toolbox import list_tools, run_tool

class UAssistant:
    def __init__(self, database: UDatabase | None = None, model=None):
        self.db = database or UDatabase()
        self.model = model or ULLMBaseline()

    def chat(self, message: str) -> str:
        message = str(message).strip()
        if not message:
            raise ValueError("메시지를 입력해줘.")
        self.db.add_message("user", message)
        lowered = message.lower()
        if lowered.startswith("/help") or lowered == "도움말":
            answer = "명령어: /help, /tools, /remember 키=값, /memory 검색어. 일반 문장은 UAI 대화 엔진으로 전달돼."
        elif lowered.startswith("/tools"):
            tools = list_tools()
            answer = f"사용 가능한 내장 도구는 {len(tools)}개야. 예: /tool math.add {{\"a\":2,\"b\":3}}"
        elif lowered.startswith("/memory "):
            query = message.split(" ",1)[1]
            found = self.db.search_memories(query)
            answer = "\n".join(f"- {x['key']}: {x['value']}" for x in found) or "관련 기억을 찾지 못했어."
        elif lowered.startswith("/remember "):
            body = message[len("/remember "):]
            if "=" not in body:
                answer = "사용법: /remember 항목=내용"
            else:
                key,value = body.split("=",1)
                self.db.remember(key.strip(), value.strip())
                answer = f"기억에 저장했어: {key.strip()}"
        elif lowered.startswith("/tool "):
            import json
            try:
                _, name, payload = message.split(" ",2)
                result = run_tool(name, json.loads(payload))
                answer = json.dumps(result, ensure_ascii=False, indent=2, default=str)
            except Exception as exc:
                answer = f"도구 실행 오류: {exc}"
        else:
            memories = self.db.search_memories(message)
            answer = self.model.generate(message)
            if memories:
                answer += "\n\n관련 저장 기억: " + "; ".join(f"{m['key']}={m['value']}" for m in memories[:3])
        self.db.add_message("assistant", answer)
        return answer
