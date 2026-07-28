from abc import ABC, abstractmethod

from core.input.actions import InputAction


class BaseInput(ABC):
    @abstractmethod
    def read_action(self) -> InputAction:
        """Read and return one normalized input action."""
        raise NotImplementedError