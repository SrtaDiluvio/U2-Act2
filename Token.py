from dataclasses import dataclass
from typing import Any
from TokenTypes import TokenType


@dataclass
class Token:
    tipo: TokenType
    lexema: str
    literal: Any
    linea: int
    columna: int

    def __str__(self) -> str:
        return (
            f"Token({self.tipo.name}, lexema={self.lexema!r}, "
            f"literal={self.literal!r}, linea={self.linea}, col={self.columna})"
        )
