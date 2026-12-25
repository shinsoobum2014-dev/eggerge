"""Stable interfaces that future UAI modules can implement."""

from typing import Any, Protocol


class LanguageModel(Protocol):
    def generate(self, prompt: str, **options: Any) -> str:
        """Generate a response from a prompt."""


class MemoryStore(Protocol):
    def remember(self, key: str, value: Any) -> None:
        """Persist a value under a key."""

    def recall(self, key: str) -> Any | None:
        """Return a remembered value, or None."""


class Agent(Protocol):
    def plan(self, task: str) -> list[str]:
        """Return a sequence of proposed task steps."""

    def execute(self, step: str, *, approved: bool = False) -> Any:
        """Execute a step; sensitive operations must require approval."""


class Reasoner(Protocol):
    def reason(self, question: str) -> str:
        """Produce a reasoned result."""
