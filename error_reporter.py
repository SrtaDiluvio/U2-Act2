from typing import List, Optional
from error_types import CompilerError


class ErrorReporter:
    TAB_WIDTH = 4

    @classmethod
    def _columna_visual(cls, linea_texto: str, columna_1_based: int) -> int:
        """
        Convierte una columna (basada en 1) del código original a su posición
        visual (basada en 0) respetando tabuladores '\t'.
        """
        if not linea_texto:
            return 0

        idx_limite = max(0, min(columna_1_based - 1, len(linea_texto)))
        col_visual = 0

        for ch in linea_texto[:idx_limite]:
            if ch == "\t":
                col_visual += cls.TAB_WIDTH - (col_visual % cls.TAB_WIDTH)
            else:
                col_visual += 1

        return col_visual

    @classmethod
    def _formatear_item(
        cls,
        item: CompilerError,
        lineas: List[str],
    ) -> str:
        encabezado = (
            f"[{item.nivel.value} | {item.fase.value} | {item.codigo}] "
            f"Línea {item.linea}, Columna {item.columna}: {item.mensaje}"
        )

        if 1 <= item.linea <= len(lineas):
            linea_original = lineas[item.linea - 1].rstrip("\r")
            col_vis = cls._columna_visual(linea_original, item.columna)
            linea_expandida = linea_original.expandtabs(cls.TAB_WIDTH)
            puntero = (" " * col_vis) + "^"
            prefijo_gutter = f"  {item.linea} | "
            espacio_gutter = " " * len(prefijo_gutter)
            bloque_codigo = (
                f"{prefijo_gutter}{linea_expandida}\n"
                f"{espacio_gutter}{puntero}"
            )
            return f"{encabezado}\n{bloque_codigo}"

        return encabezado

    @classmethod
    def print_errors(
        cls,
        errores: List[CompilerError],
        warnings: Optional[List[CompilerError]] = None,
        source_code: str = "",
    ) -> None:
        warnings = warnings or []
        lineas = source_code.split("\n") if source_code else []

        if not errores and not warnings:
            print("\nNo se detectaron errores ni advertencias.")
            return

        if errores:
            print("\n=== ERRORES DETECTADOS ===")
            for err in errores:
                print(cls._formatear_item(err, lineas))

        if warnings:
            print("\n=== ADVERTENCIAS DETECTADAS ===")
            for warn in warnings:
                print(cls._formatear_item(warn, lineas))
