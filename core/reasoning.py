"""Small deterministic reasoning helpers for UAI."""
from dataclasses import dataclass


@dataclass(frozen=True)
class ReasoningStep:
    number: int
    title: str
    detail: str


class UReasoner:
    """Produces an inspectable problem-solving outline, not hidden chain-of-thought."""

    def outline(self, question: str) -> list[dict]:
        if not question.strip():
            raise ValueError("question cannot be empty")
        steps = [
            ("문제 정의", "질문에서 원하는 결과와 제한 조건을 추린다."),
            ("정보 확인", "주어진 사실과 아직 모르는 정보를 구분한다."),
            ("접근 방법", "작업을 작은 단계로 나누고 적절한 도구를 고른다."),
            ("검증", "결과가 요청과 일치하는지 확인하고 불확실성을 표시한다."),
        ]
        return [ReasoningStep(i, title, detail).__dict__ for i, (title, detail) in enumerate(steps, 1)]
