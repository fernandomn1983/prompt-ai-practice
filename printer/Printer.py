from typing import Protocol


class Printer(Protocol):

    def print_data(self, data: str) -> None:
        ...
