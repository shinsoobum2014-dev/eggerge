"""Conservative task planner for UAI."""
from .toolbox import list_tools

class UAgent:
    """Suggests plans; does not execute arbitrary shell commands or mutate files."""
    def plan(self, task: str) -> list[str]:
        task = task.strip()
        if not task:
            return []
        return [
            "요청을 짧은 목표로 정리한다.",
            "필요한 정보와 사용할 수 있는 UAI 내장 도구를 확인한다.",
            "읽기 전용 작업부터 수행하고 결과를 검토한다.",
            "파일 변경, 외부 전송 등 영향이 있는 작업은 사용자 승인을 먼저 받는다."
        ]

    def available_tools(self):
        return list_tools()
