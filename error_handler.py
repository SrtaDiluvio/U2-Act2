from typing import List, Optional
from error_types import (
    CompilerError,
    ERRORES_LEXICOS,
    FaseError,
    NivelError,
)


class FatalCompilerError(Exception):
    """Se lanza cuando ocurre un error fatal que impide continuar."""
    def __init__(self, error: CompilerError):
        self.error = error
        super().__init__(error.mensaje)


class ErrorHandler:
    def __init__(self, max_errores: int = 50):
        self.errores: List[CompilerError] = []
        self.warnings: List[CompilerError] = []
        self.fatal_error: Optional[CompilerError] = None
        self.max_errores = max_errores

    @property
    def has_errores(self) -> bool:
        return len(self.errores) > 0 or self.fatal_error is not None

    @property
    def has_warnings(self) -> bool:
        return len(self.warnings) > 0

    def report(
        self,
        codigo: str,
        mensaje: str,
        linea: int,
        columna: int,
        posicion: int = 0,
        nivel: NivelError = NivelError.ERROR,
        fase: FaseError = FaseError.LEXICO,
        detalles: Optional[str] = None,
        es_fatal: bool = False,
    ) -> CompilerError:
        nivel_efectivo = NivelError.FATAL if es_fatal else nivel
        err = CompilerError(
            codigo=codigo,
            mensaje=mensaje,
            nivel=nivel_efectivo,
            fase=fase,
            linea=max(1, linea),
            columna=max(1, columna),
            posicion=max(0, posicion),
            detalles=detalles,
        )

        if nivel_efectivo == NivelError.WARNING:
            self.warnings.append(err)
        else:
            self.errores.append(err)
            if es_fatal:
                self.fatal_error = err
                raise FatalCompilerError(err)

        return err

    def report_fatal(
        self,
        codigo: str,
        mensaje: str,
        linea: int,
        columna: int,
        posicion: int = 0,
        fase: FaseError = FaseError.LEXICO,
        detalles: Optional[str] = None,
    ) -> None:
        self.report(
            codigo=codigo,
            mensaje=mensaje,
            linea=linea,
            columna=columna,
            posicion=posicion,
            nivel=NivelError.FATAL,
            fase=fase,
            detalles=detalles,
            es_fatal=True,
        )

    def report_unknown_char(
        self,
        caracter: str,
        linea: int,
        columna: int,
        posicion: int = 0,
    ) -> CompilerError:
        spec = ERRORES_LEXICOS["LEX_001"]
        mensaje = spec.mensaje_base.format(char=caracter)
        return self.report(
            codigo=spec.codigo,
            mensaje=mensaje,
            linea=linea,
            columna=columna,
            posicion=posicion,
            nivel=spec.nivel_defecto,
            fase=spec.fase,
        )

    def report_unterminated_string(
        self,
        linea: int,
        columna: int,
        posicion: int = 0,
    ) -> CompilerError:
        spec = ERRORES_LEXICOS["LEX_002"]
        return self.report(
            codigo=spec.codigo,
            mensaje=spec.mensaje_base,
            linea=linea,
            columna=columna,
            posicion=posicion,
            nivel=spec.nivel_defecto,
            fase=spec.fase,
        )
