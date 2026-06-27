grammar MiniRust;

@lexer::header {
from utils.lexerror import *
}

// ====================
// Parser Rules
// ====================

program
    : structDecl* funcDecl* EOF
    ;

// ---- Struct ----

structDecl
    : STRUCT ID LBRACE fieldList RBRACE
    ;

fieldList
    : fieldDecl (COMMA fieldDecl)*
    ;

fieldDecl
    : ID COLON typeSpec
    ;

// ---- Types ----

typeSpec
    : I32
    | F32
    | BOOL_TYPE
    | VOID
    | STRING_TYPE
    | ID
    | LBRACKET typeSpec SEMI INT_LIT RBRACKET
    ;

// ---- Function ----

funcDecl
    : FN ID LPAREN paramList RPAREN (ARROW typeSpec)? block
    ;

paramList
    : (param (COMMA param)*)?
    ;

param
    : ID COLON typeSpec
    ;

// ---- Block & Statements ----

block
    : LBRACE blockItem* RBRACE
    ;

blockItem
    : varDecl
    | statement
    ;

varDecl
    : LET MUT ID COLON typeSpec (ASSIGN expr)? SEMI
    | LET MUT ID ASSIGN expr SEMI
    | LET ID (COLON typeSpec)? ASSIGN expr SEMI
    ;

statement
    : exprStmt
    | ifStmt
    | whileStmt
    | forStmt
    | switchStmt
    | returnStmt
    | breakStmt
    | continueStmt
    | block
    ;

exprStmt
    : expr SEMI
    ;

ifStmt
    : IF expr block (ELSE (block | ifStmt))?
    ;

whileStmt
    : WHILE expr block
    ;

forStmt
    : FOR ID IN expr DOTDOT expr block
    ;

switchStmt
    : SWITCH expr LBRACE caseClause+ defaultClause? RBRACE
    | SWITCH expr LBRACE defaultClause caseClause+ RBRACE
    ;

caseClause
    : CASE literal COLON statement*
    ;

defaultClause
    : DEFAULT COLON statement*
    ;

returnStmt
    : RETURN expr? SEMI
    ;

breakStmt
    : BREAK SEMI
    ;

continueStmt
    : CONTINUE SEMI
    ;

literal
    : INT_LIT
    | FLOAT_LIT
    | TRUE
    | FALSE
    ;

// ---- Expressions (precedence: lowest → highest) ----

expr
    : assignExpr
    ;

assignExpr
    : lvalue ASSIGN assignExpr
    | orExpr
    ;

lvalue
    : lvalue DOT ID
    | lvalue LBRACKET expr RBRACKET
    | ID
    ;

orExpr
    : orExpr OR andExpr
    | andExpr
    ;

andExpr
    : andExpr AND eqExpr
    | eqExpr
    ;

eqExpr
    : relExpr ((EQEQ | NEQ) relExpr)?
    ;

relExpr
    : addExpr ((LT | LEQ | GT | GEQ) addExpr)?
    ;

addExpr
    : addExpr (PLUS | MINUS) mulExpr
    | mulExpr
    ;

mulExpr
    : mulExpr (STAR | SLASH | PERCENT) unaryExpr
    | unaryExpr
    ;

unaryExpr
    : (MINUS | NOT) unaryExpr
    | postfixExpr
    ;

postfixExpr
    : postfixExpr LBRACKET expr RBRACKET
    | postfixExpr DOT ID
    | atom
    ;

argList
    : (expr (COMMA expr)*)?
    ;

atom
    : INT_LIT
    | FLOAT_LIT
    | TRUE
    | FALSE
    | STRING_LIT
    | ID LPAREN argList RPAREN
    | ID LBRACE initList RBRACE
    | ID
    | LPAREN expr RPAREN
    | LBRACKET (expr (COMMA expr)*)? RBRACKET
    ;

initList
    : initField (COMMA initField)*
    ;

initField
    : ID COLON expr
    ;

// ====================
// Lexer Rules
// ====================

// --- Keywords (must come before ID) ---
LET         : 'let';
MUT         : 'mut';
FN          : 'fn';
STRUCT      : 'struct';
IF          : 'if';
ELSE        : 'else';
WHILE       : 'while';
FOR         : 'for';
IN          : 'in';
BREAK       : 'break';
CONTINUE    : 'continue';
SWITCH      : 'switch';
CASE        : 'case';
DEFAULT     : 'default';
RETURN      : 'return';
I32         : 'i32';
F32         : 'f32';
BOOL_TYPE   : 'bool';
VOID        : 'void';
STRING_TYPE : 'string';
TRUE        : 'true';
FALSE       : 'false';

// --- Multi-char operators (must come before single-char) ---
EQEQ        : '==';
NEQ         : '!=';
LEQ         : '<=';
GEQ         : '>=';
AND         : '&&';
OR          : '||';
ARROW       : '->';
DOTDOT      : '..';

// --- Single-char operators ---
LT          : '<';
GT          : '>';
NOT         : '!';
PLUS        : '+';
MINUS       : '-';
STAR        : '*';
SLASH       : '/';
PERCENT     : '%';
ASSIGN      : '=';
DOT         : '.';

// --- Punctuation ---
SEMI        : ';';
COMMA       : ',';
COLON       : ':';
LPAREN      : '(';
RPAREN      : ')';
LBRACE      : '{';
RBRACE      : '}';
LBRACKET    : '[';
RBRACKET    : ']';

// --- Number literals (FLOAT before INT for longest match) ---
FLOAT_LIT   : [0-9]+ '.' [0-9]+ ([eE] [+-]? [0-9]+)?
            | [0-9]+ [eE] [+-]? [0-9]+
            ;

INT_LIT     : [0-9]+;

// --- String literal ---
STRING_LIT  : '"' STR_CHAR* '"' {
    s = self.text[1:-1]
    s = s.replace('\\\\', '\x00').replace('\\n', '\n').replace('\\t', '\t').replace('\\' + '"', '"').replace('\x00', '\\')
    self.text = s
};
fragment STR_CHAR : ~["\n\r\\] | '\\' [nt"\\];

// --- Identifier (after all keywords) ---
ID          : [a-zA-Z_][a-zA-Z0-9_]*;

// --- Whitespace & Comments ---
WS          : [ \t\r\n\f]+ -> skip;
COMMENT     : ('//' ~[\r\n]* | '/*' .*? '*/') -> skip;

// --- Lexical errors (must come before ERROR_TOKEN) ---
ILLEGAL_ESCAPE : '"' STR_CHAR* '\\' ~[nt"\\\n\r] {
    raise IllegalEscape(self.text[1:], self.line)
};

UNCLOSE_STRING : '"' STR_CHAR* ('\\' ('\r' | '\n' | EOF) | ('\r' | '\n' | EOF)) {
    s = self.text[1:]
    if s and s[-1] in '\r\n': s = s[:-1]
    raise UncloseString(s, self.line)
};

ERROR_TOKEN : . { raise ErrorToken(self.text, self.line) };
