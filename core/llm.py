"""ULLM: local GGUF inference plus a transparent baseline."""
import os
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
        if not text: return "무엇을 도와줄까?"
        if any(word in text.lower() for word in ("안녕", "hello", "반가")):
            return "안녕! 나는 UAI야. 무엇을 함께 만들어 볼까?"
        if "네 이름" in text or "너는 누구" in text:
            return "나는 UAI(Universal Artificial Intelligence)의 초기 대화 엔진이야."
        if "시간" in text:
            from datetime import datetime
            return "현재 PC의 시간은 " + datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S") + "이야."
        return "로컬 언어 모델이 아직 준비되지 않았어. /model status로 상태를 확인하고 /model download로 모델을 내려받아줘."

class ULocalLLM:
    """Qwen2.5 0.5B Instruct GGUF, CPU inference through llama.cpp."""
    name = "Qwen2.5 0.5B Instruct (GGUF, CPU)"
    trained = True
    model_filename = "qwen2.5-0.5b-instruct-q4_k_m.gguf"
    model_url = ("https://huggingface.co/bartowski/Qwen2.5-0.5B-Instruct-GGUF/"
                 "resolve/main/Qwen2.5-0.5B-Instruct-Q4_K_M.gguf")
    def __init__(self, model_dir=None, auto_download=True):
        from pathlib import Path
        self.model_dir = Path(model_dir) if model_dir else Path.home() / ".uai" / "models"
        self.model_path = self.model_dir / self.model_filename
        self.auto_download = auto_download
        self._model = None
    def status(self):
        if self._model is not None: return "loaded"
        return "downloaded" if self.model_path.exists() else "not_downloaded"
    def download(self):
        import urllib.request
        self.model_dir.mkdir(parents=True, exist_ok=True)
        partial = self.model_path.with_suffix(self.model_path.suffix + ".part")
        request = urllib.request.Request(self.model_url, headers={"User-Agent": "UAI/0.6"})
        try:
            with urllib.request.urlopen(request, timeout=60) as response, partial.open("wb") as output:
                total = int(response.headers.get("Content-Length", "0") or 0)
                received = 0
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk: break
                    output.write(chunk)
                    received += len(chunk)
                if total and received != total:
                    raise IOError(f"모델 다운로드가 완전하지 않아: {received}/{total} bytes")
            if partial.stat().st_size < 50_000_000:
                raise IOError("모델 파일 크기가 예상보다 작아. 다운로드 주소를 확인해줘.")
            partial.replace(self.model_path)
            return self.model_path
        except Exception:
            partial.unlink(missing_ok=True)
            raise
    def load(self):
        if self._model is not None: return self._model
        try:
            from llama_cpp import Llama
        except ImportError as exc:
            raise RuntimeError("llama-cpp-python이 설치되지 않았어. 공식 UAI Windows EXE를 사용해줘.") from exc
        if not self.model_path.exists():
            if not self.auto_download: raise FileNotFoundError("모델 파일이 없어. /model download를 실행해줘.")
            self.download()
        self._model = Llama(model_path=str(self.model_path), n_ctx=2048,
            n_threads=max(2, min(8, os.cpu_count() or 4)), n_gpu_layers=0, verbose=False)
        return self._model
    def generate(self, prompt: str, **options) -> str:
        result = self.load().create_chat_completion(
            messages=[
                {"role":"system","content":"너는 UAI라는 로컬 AI 비서야. 한국어로 정확하고 친절하게 답해. 모르는 사실은 모른다고 말해."},
                {"role":"user","content":str(prompt)}],
            temperature=float(options.get("temperature",0.7)),
            max_tokens=int(options.get("max_tokens",384)))
        return result["choices"][0]["message"]["content"].strip()

class ULLM:
    def __init__(self, model_dir=None, auto_download=True):
        self.local = ULocalLLM(model_dir=model_dir, auto_download=auto_download)
        self.baseline = ULLMBaseline()
        self.last_error = None
    def status(self):
        return {"engine":"llama-cpp-python" if self.local._model is not None else "not_loaded",
                "model":self.local.name,"model_status":self.local.status(),
                "model_path":str(self.local.model_path),"last_error":self.last_error}
    def download(self):
        return self.local.download()
    def generate(self, prompt: str, **options) -> str:
        if any(word in prompt.lower() for word in ("안녕","hello","반가")) and self.local.status()=="not_downloaded":
            return self.baseline.generate(prompt, **options)
        try:
            self.last_error = None
            return self.local.generate(prompt, **options)
        except Exception as exc:
            self.last_error = str(exc)
            return self.baseline.generate(prompt, **options) + f"\n\n[로컬 LLM 상태] {exc}"
