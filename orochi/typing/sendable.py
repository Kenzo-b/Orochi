import abc

class Sendable(metaclass=abc.ABCMeta):
    """
    Interface Sendable
    """

    @abc.abstractmethod
    async def send(self) -> None:
        pass