from Scanner import Scanner
from error_handler import ErrorHandler
from error_reporter import ErrorReporter


def main():
    code = '\tx = 10 @\n\tmsg = "hola sin cerrar'

    print("--- INICIANDO ANÁLISIS LÉXICO ---")
    # 1. Instanciar el manejador de errores
    error_handler = ErrorHandler()

    # 2. Instanciar el Scanner pasando el error_handler
    scanner = Scanner(code, error_handler)

    # 3. Escanear tokens
    tokens = scanner.scan_tokens()

    # 4. Mostrar tokens reconocidos
    print("\n=== TOKENS GENERADOS ===")
    for token in tokens:
        print(token)

    # 5. Imprimir errores y advertencias formateados con contexto de código
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=code,
    )

    # 6. Resumen de estado
    if error_handler.has_errores:
        print("\n[!] El análisis léxico encontró errores. La ejecución posterior se ha detenido.")
    else:
        print("\n[OK] Análisis léxico completado sin errores.")


if __name__ == "__main__":
    main()
