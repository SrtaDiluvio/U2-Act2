from typing import List, Optional
from TokenTypes import TokenType
from Token import Token
from error_handler import ErrorHandler, FatalCompilerError


class Scanner:
    def __init__(self, fuente: str, error_handler: Optional[ErrorHandler] = None):
        self.fuente = fuente
        self.tokens: List[Token] = []
        self.inicio = 0
        self.actual = 0
        self.linea = 1
        self.columna = 1
        self.posicion = 0
        # Inyección del manejador de errores
        self.error_handler = error_handler if error_handler is not None else ErrorHandler()

    def is_at_end(self) -> bool:
        return self.actual >= len(self.fuente)

    def advance(self) -> str:
        ch = self.fuente[self.actual]
        self.actual += 1
        self.posicion = self.actual - 1
        self.columna += 1
        return ch

    def peek(self) -> str:
        if self.is_at_end():
            return "\0"
        return self.fuente[self.actual]

    def match(self, esperado: str) -> bool:
        if self.is_at_end() or self.fuente[self.actual] != esperado:
            return False
        self.actual += 1
        self.posicion = self.actual - 1
        self.columna += 1
        return True

    def add_token(self, tipo: TokenType, literal: object = None) -> None:
        lexema = self.fuente[self.inicio:self.actual]
        col_token = max(1, self.columna - len(lexema))
        self.tokens.append(
            Token(
                tipo=tipo,
                lexema=lexema,
                literal=literal,
                linea=self.linea,
                columna=col_token,
            )
        )

    def scan_tokens(self) -> List[Token]:
        while not self.is_at_end():
            self.inicio = self.actual
            try:
                self.scan_token()
            except FatalCompilerError:
                break

        self.tokens.append(
            Token(
                tipo=TokenType.EOF,
                lexema="",
                literal=None,
                linea=self.linea,
                columna=self.columna,
            )
        )
        return self.tokens

    def scan_token(self) -> None:
        c = self.advance()
        if c == "(":
            self.add_token(TokenType.PAREN_IZQ)
        elif c == ")":
            self.add_token(TokenType.PAREN_DER)
        elif c == "{":
            self.add_token(TokenType.LLAVE_IZQ)
        elif c == "}":
            self.add_token(TokenType.LLAVE_DER)
        elif c == "[":
            self.add_token(TokenType.CORCHETE_IZQ)
        elif c == "]":
            self.add_token(TokenType.CORCHETE_DER)
        elif c == ",":
            self.add_token(TokenType.COMA)
        elif c == ".":
            self.add_token(TokenType.PUNTO)
        elif c == ";":
            self.add_token(TokenType.PUNTO_COMA)
        elif c == ":":
            self.add_token(TokenType.DOS_PUNTOS)
        elif c == "=":
            self.add_token(TokenType.IGUAL if self.match("=") else TokenType.ASIGNACION)
        elif c == "!":
            self.add_token(TokenType.DIFERENTE if self.match("=") else TokenType.NOT)
        elif c == "<":
            self.add_token(TokenType.MENOR_IGUAL if self.match("=") else TokenType.MENOR)
        elif c == ">":
            self.add_token(TokenType.MAYOR_IGUAL if self.match("=") else TokenType.MAYOR)
        elif c == "+":
            self.add_token(TokenType.SUMA)
        elif c == "-":
            self.add_token(TokenType.RESTA)
        elif c == "*":
            self.add_token(TokenType.MULTIPLICACION)
        elif c == "/":
            if self.match("/"):
                while self.peek() != "\n" and not self.is_at_end():
                    self.advance()
            else:
                self.add_token(TokenType.DIVISION)
        elif c == "%":
            self.add_token(TokenType.MODULO)
        elif c in " \t\r":
            pass
        elif c == "\n":
            self.add_token(TokenType.NUEVA_LINEA)
            self.linea += 1
            self.columna = 1
        elif c == '"':
            self.string()
        elif c.isdigit():
            self.number()
        elif c.isalpha() or c == "_":
            self.identifier()
        else:
            # En lugar de lanzar una excepción, se reporta al error_handler
            col_error = max(1, self.columna - 1)
            self.error_handler.report_unknown_char(c, self.linea, col_error, self.inicio)

    def string(self) -> None:
        # 1. Capturar la posición exacta de la comilla de apertura (")
        linea_inicio = self.linea
        col_inicio = max(1, self.columna - 1)
        pos_inicio = self.inicio

        while self.peek() != '"' and not self.is_at_end():
            if self.peek() == "\n":
                self.linea += 1
                self.columna = 1
            self.advance()

        if self.is_at_end():
            # Pasamos la línea y columna donde se abrió la cadena
            self.error_handler.report_unterminated_string(
                linea=linea_inicio,
                columna=col_inicio,
                posicion=pos_inicio,
            )
            return

        # Consumir la comilla de cierre (")
        self.advance()
        value = self.fuente[self.inicio + 1:self.actual - 1]
        self.add_token(TokenType.CADENA, value)

    def number(self) -> None:
        while self.peek().isdigit():
            self.advance()
        if self.peek() == "." and self.actual + 1 < len(self.fuente) and self.fuente[self.actual + 1].isdigit():
            self.advance()
            while self.peek().isdigit():
                self.advance()
        lexema = self.fuente[self.inicio:self.actual]
        valor = float(lexema) if "." in lexema else int(lexema)
        self.add_token(TokenType.NUMERO, valor)

    def identifier(self) -> None:
        while self.peek().isalnum() or self.peek() == "_":
            self.advance()
        self.add_token(TokenType.IDENTIFICADOR)
