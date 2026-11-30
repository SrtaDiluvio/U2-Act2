from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, Optional


class NivelError(str, Enum):
    ERROR = "ERROR"
    WARNING = "WARNING"
    FATAL = "FATAL"


class FaseError(str, Enum):
    LEXICO = "LEXICO"
    SINTACTICO = "SINTACTICO"
    SEMANTICO = "SEMANTICO"


@dataclass
class ErrorCode:
    codigo: str
    titulo: str
    mensaje_base: str
    fase: FaseError
    nivel_defecto: NivelError = NivelError.ERROR


@dataclass
class CompilerError:
    codigo: str
    mensaje: str
    nivel: NivelError
    fase: FaseError
    linea: int
    columna: int
    posicion: int = 0
    detalles: Optional[str] = None
    metadata: Dict[str, object] = field(default_factory=dict)


ERRORES_LEXICOS: Dict[str, ErrorCode] = {
    "LEX_001": ErrorCode(
        codigo="LEX_001",
        titulo="Carácter desconocido",
        mensaje_base="Carácter no reconocido '{char}'",
        fase=FaseError.LEXICO,
        nivel_defecto=NivelError.ERROR,
    ),
    "LEX_002": ErrorCode(
        codigo="LEX_002",
        titulo="Cadena sin terminar",
        mensaje_base="Cadena de texto sin cerrar antes del fin del archivo",
        fase=FaseError.LEXICO,
        nivel_defecto=NivelError.ERROR,
    ),
}

ERRORES_SINTACTICOS: Dict[str, ErrorCode] = {
    "SYN_001": ErrorCode(
        codigo="SYN_001",
        titulo="Token inesperado",
        mensaje_base="No se esperaba el token '{token}'",
        fase=FaseError.SINTACTICO,
        nivel_defecto=NivelError.ERROR,
    ),
}

ERRORES_SEMANTICOS: Dict[str, ErrorCode] = {
    "SEM_001": ErrorCode(
        codigo="SEM_001",
        titulo="Identificador no declarado",
        mensaje_base="El identificador '{nombre}' no ha sido declarado",
        fase=FaseError.SEMANTICO,
        nivel_defecto=NivelError.ERROR,
    ),
}
