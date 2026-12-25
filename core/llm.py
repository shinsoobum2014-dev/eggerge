"""ULLM prototype components.

This is a tokenizer and transparent rule-based baseline, not a trained neural LLM.
"""
import re
from collections import Counter

class UTokenizer:
    def encode(self, text: str) -> list[str]:
        return re.findall(r"[가-힣]+|[A-Za-z]+|\d+|[^\w\s]", text.lower())

    def decode(self, tokens: list[str]) -> str:
        return " ".join(tokens)

    def vocabulary(self, texts: list[str], min_frequency: int = 1) -> dict[str, int]:
        counts = Counter(token for text in texts for token in self.encode(text))
        return {token:index for index,(token,count) in enumerate(
            (item for item in sorted(counts.items(), key=lambda x:(-x[1],x[0])) if item[1] >= min_frequency))}

class ULLMBaseline:
    name = "ULLM Rule Baseline"
    trained = False

    def generate(self, prompt: str, **options) -> str:
        text = prompt.strip()
        if not text:
            return "무엇을 도와줄까?"
        if any(word in text.lower() for word in ("안녕", "hello", "반가")):
            return "안녕! 나는 UAI야. 무엇을 함께 만들어 볼까?"
        if "네 이름" in text or "너는 누구" in text:
            return "나는 UAI(Universal Artificial Intelligence)의 초기 대화 엔진이야."
        if "시간" in text:
            from datetime import datetime
            return "현재 PC의 시간은 " + datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S") + "이야."
        if text.endswith("?"):
            return ("좋은 질문이야. 현재 ULLM은 아직 학습된 대형 언어 모델이 아니라 초기 규칙 기반 엔진이야. "
                    "질문을 더 구체적으로 나누면 UAI의 도구와 기억 기능으로 도와줄 수 있어.")
        return ("메시지를 받았어. 현재 UAI는 자체 모델 개발 초기 단계라 자유로운 문장 생성 능력은 제한적이야. "
                "대화 저장, 기억 검색, 내장 도구 실행 기능은 사용할 수 있어.")
