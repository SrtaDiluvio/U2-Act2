Analizador Léxico con Gestor de Errores

Autor: Lluvia Rubí Hernández Flores

Descripción

Este proyecto implementa un Analizador Léxico (Scanner) en Python integrado con un sistema estructurado de gestión, manejo y reporte de errores. En lugar de detener la ejecución bruscamente mediante excepciones directas de Python ante anomalías léxicas (como caracteres desconocidos o cadenas de texto sin cerrar), el analizador registra cada incidencia con su contexto exacto y muestra una representación visual con puntero (^) en la línea y columna donde ocurrió el fallo.

Estructura del Proyecto

error_types.py: Define los enumeradores de severidad (NivelError) y etapa del compilador (FaseError), así como las estructuras ErrorCode, CompilerError y los catálogos de códigos de error (ERRORES_LEXICOS, ERRORES_SINTACTICOS, ERRORES_SEMANTICOS).

error_handler.py: Implementa la clase ErrorHandler para almacenar dinámicamente errores y advertencias (warnings), verificar banderas de estado (has_errores), gestionar errores fatales (FatalCompilerError) y ofrecer métodos utilitarios de reporte (report_unknown_char, report_unterminated_string, etc.).

error_reporter.py: Implementa ErrorReporter para formatear la salida visual en consola, extrayendo la línea exacta del código fuente, respetando la tabulación (\t) y posicionando el puntero (^) en la columna precisa del error.

TokenTypes.py: Enumeración de los tipos de tokens soportados por el lenguaje.

Token.py: Define la clase Token con su tipo, lexema, valor literal, línea y columna.

Scanner.py: Analizador léxico que recorre el código fuente, genera los tokens válidos y delega los errores léxicos al ErrorHandler.

main.py: Script principal de ejecución que conecta el flujo completo: instancia el ErrorHandler, lo inyecta en el Scanner, ejecuta el escaneo, imprime tokens y errores formateados, y detiene el flujo posterior si se detectaron errores.

Ejecución

Para ejecutar el analizador léxico con el caso de prueba incluido:

python main.py


Ejemplo de Salida

Ante un código fuente con errores léxicos:

=== ERRORES DETECTADOS ===
[ERROR | LEXICO | LEX_001] Línea 1, Columna 10: Carácter no reconocido '@'
  1 |     x = 10 @
                 ^
[ERROR | LEXICO | LEX_002] Línea 2, Columna 8: Cadena de texto sin cerrar antes del fin del archivo
  2 |     msg = "hola sin cerrar
               ^
