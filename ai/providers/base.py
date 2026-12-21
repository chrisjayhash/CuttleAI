"""Contracts shared by AI provider adapters."""
from abc import ABC, abstractmethod
from typing import Any


class AIProvider(ABC):
    @abstractmethod
    def generate(self, messages: list[dict[str, str]], **options: Any) -> str:
        """Generate a text response from a normalized message list."""
        raise NotImplementedError
