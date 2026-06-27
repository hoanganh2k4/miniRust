# Generated from src/grammar/MiniRust.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,58,403,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,2,32,7,32,2,33,
        7,33,2,34,7,34,2,35,7,35,2,36,7,36,2,37,7,37,1,0,5,0,78,8,0,10,0,
        12,0,81,9,0,1,0,1,0,1,1,1,1,3,1,87,8,1,1,2,1,2,1,2,1,2,1,2,1,2,1,
        3,1,3,1,3,5,3,98,8,3,10,3,12,3,101,9,3,1,3,3,3,104,8,3,1,4,1,4,1,
        4,1,4,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,122,8,
        5,1,6,1,6,1,6,1,6,1,6,1,6,1,6,3,6,131,8,6,1,6,1,6,1,7,1,7,1,7,5,
        7,138,8,7,10,7,12,7,141,9,7,3,7,143,8,7,1,8,1,8,1,8,1,8,1,9,1,9,
        5,9,151,8,9,10,9,12,9,154,9,9,1,9,1,9,1,10,1,10,3,10,160,8,10,1,
        11,1,11,3,11,164,8,11,1,11,1,11,1,11,3,11,169,8,11,1,11,1,11,3,11,
        173,8,11,1,11,1,11,1,12,1,12,1,12,1,12,1,12,1,12,1,12,1,12,3,12,
        185,8,12,1,13,1,13,1,13,1,14,1,14,1,14,1,14,1,14,1,14,3,14,196,8,
        14,3,14,198,8,14,1,15,1,15,1,15,1,15,1,16,1,16,1,16,1,16,1,16,1,
        16,1,16,1,16,1,17,1,17,1,17,1,17,1,17,5,17,217,8,17,10,17,12,17,
        220,9,17,1,17,1,17,1,18,1,18,1,18,1,18,5,18,228,8,18,10,18,12,18,
        231,9,18,1,19,1,19,1,19,5,19,236,8,19,10,19,12,19,239,9,19,1,20,
        1,20,3,20,243,8,20,1,20,1,20,1,21,1,21,1,21,1,22,1,22,1,22,1,23,
        1,23,1,24,1,24,1,25,1,25,1,25,3,25,260,8,25,1,26,1,26,1,26,1,26,
        1,26,1,26,5,26,268,8,26,10,26,12,26,271,9,26,1,27,1,27,1,27,1,27,
        1,27,1,27,5,27,279,8,27,10,27,12,27,282,9,27,1,28,1,28,1,28,3,28,
        287,8,28,1,29,1,29,1,29,3,29,292,8,29,1,30,1,30,1,30,1,30,1,30,1,
        30,5,30,300,8,30,10,30,12,30,303,9,30,1,31,1,31,1,31,1,31,1,31,1,
        31,5,31,311,8,31,10,31,12,31,314,9,31,1,32,1,32,1,32,3,32,319,8,
        32,1,33,1,33,1,33,1,33,1,33,1,33,1,33,1,33,1,33,1,33,1,33,1,33,1,
        33,1,33,1,33,1,33,1,33,1,33,1,33,1,33,1,33,1,33,1,33,5,33,344,8,
        33,10,33,12,33,347,9,33,1,34,1,34,1,34,5,34,352,8,34,10,34,12,34,
        355,9,34,3,34,357,8,34,1,35,1,35,1,35,1,35,1,35,1,35,1,35,1,35,1,
        35,1,35,1,35,1,35,1,35,1,35,1,35,1,35,1,35,1,35,1,35,5,35,378,8,
        35,10,35,12,35,381,9,35,3,35,383,8,35,1,35,3,35,386,8,35,1,36,1,
        36,1,36,5,36,391,8,36,10,36,12,36,394,9,36,1,36,3,36,397,8,36,1,
        37,1,37,1,37,1,37,1,37,0,5,52,54,60,62,66,38,0,2,4,6,8,10,12,14,
        16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,
        60,62,64,66,68,70,72,74,0,6,2,0,21,22,50,51,1,0,23,24,2,0,25,26,
        31,32,1,0,34,35,1,0,36,38,2,0,33,33,35,35,422,0,79,1,0,0,0,2,86,
        1,0,0,0,4,88,1,0,0,0,6,94,1,0,0,0,8,105,1,0,0,0,10,121,1,0,0,0,12,
        123,1,0,0,0,14,142,1,0,0,0,16,144,1,0,0,0,18,148,1,0,0,0,20,159,
        1,0,0,0,22,161,1,0,0,0,24,184,1,0,0,0,26,186,1,0,0,0,28,189,1,0,
        0,0,30,199,1,0,0,0,32,203,1,0,0,0,34,211,1,0,0,0,36,223,1,0,0,0,
        38,232,1,0,0,0,40,240,1,0,0,0,42,246,1,0,0,0,44,249,1,0,0,0,46,252,
        1,0,0,0,48,254,1,0,0,0,50,256,1,0,0,0,52,261,1,0,0,0,54,272,1,0,
        0,0,56,283,1,0,0,0,58,288,1,0,0,0,60,293,1,0,0,0,62,304,1,0,0,0,
        64,318,1,0,0,0,66,320,1,0,0,0,68,356,1,0,0,0,70,385,1,0,0,0,72,387,
        1,0,0,0,74,398,1,0,0,0,76,78,3,2,1,0,77,76,1,0,0,0,78,81,1,0,0,0,
        79,77,1,0,0,0,79,80,1,0,0,0,80,82,1,0,0,0,81,79,1,0,0,0,82,83,5,
        0,0,1,83,1,1,0,0,0,84,87,3,4,2,0,85,87,3,12,6,0,86,84,1,0,0,0,86,
        85,1,0,0,0,87,3,1,0,0,0,88,89,5,4,0,0,89,90,5,53,0,0,90,91,5,46,
        0,0,91,92,3,6,3,0,92,93,5,47,0,0,93,5,1,0,0,0,94,99,3,8,4,0,95,96,
        5,42,0,0,96,98,3,8,4,0,97,95,1,0,0,0,98,101,1,0,0,0,99,97,1,0,0,
        0,99,100,1,0,0,0,100,103,1,0,0,0,101,99,1,0,0,0,102,104,5,42,0,0,
        103,102,1,0,0,0,103,104,1,0,0,0,104,7,1,0,0,0,105,106,5,53,0,0,106,
        107,5,43,0,0,107,108,3,10,5,0,108,9,1,0,0,0,109,122,5,16,0,0,110,
        122,5,17,0,0,111,122,5,18,0,0,112,122,5,19,0,0,113,122,5,20,0,0,
        114,122,5,53,0,0,115,116,5,48,0,0,116,117,3,10,5,0,117,118,5,41,
        0,0,118,119,5,51,0,0,119,120,5,49,0,0,120,122,1,0,0,0,121,109,1,
        0,0,0,121,110,1,0,0,0,121,111,1,0,0,0,121,112,1,0,0,0,121,113,1,
        0,0,0,121,114,1,0,0,0,121,115,1,0,0,0,122,11,1,0,0,0,123,124,5,3,
        0,0,124,125,5,53,0,0,125,126,5,44,0,0,126,127,3,14,7,0,127,130,5,
        45,0,0,128,129,5,29,0,0,129,131,3,10,5,0,130,128,1,0,0,0,130,131,
        1,0,0,0,131,132,1,0,0,0,132,133,3,18,9,0,133,13,1,0,0,0,134,139,
        3,16,8,0,135,136,5,42,0,0,136,138,3,16,8,0,137,135,1,0,0,0,138,141,
        1,0,0,0,139,137,1,0,0,0,139,140,1,0,0,0,140,143,1,0,0,0,141,139,
        1,0,0,0,142,134,1,0,0,0,142,143,1,0,0,0,143,15,1,0,0,0,144,145,5,
        53,0,0,145,146,5,43,0,0,146,147,3,10,5,0,147,17,1,0,0,0,148,152,
        5,46,0,0,149,151,3,20,10,0,150,149,1,0,0,0,151,154,1,0,0,0,152,150,
        1,0,0,0,152,153,1,0,0,0,153,155,1,0,0,0,154,152,1,0,0,0,155,156,
        5,47,0,0,156,19,1,0,0,0,157,160,3,22,11,0,158,160,3,24,12,0,159,
        157,1,0,0,0,159,158,1,0,0,0,160,21,1,0,0,0,161,163,5,1,0,0,162,164,
        5,2,0,0,163,162,1,0,0,0,163,164,1,0,0,0,164,165,1,0,0,0,165,168,
        5,53,0,0,166,167,5,43,0,0,167,169,3,10,5,0,168,166,1,0,0,0,168,169,
        1,0,0,0,169,172,1,0,0,0,170,171,5,39,0,0,171,173,3,48,24,0,172,170,
        1,0,0,0,172,173,1,0,0,0,173,174,1,0,0,0,174,175,5,41,0,0,175,23,
        1,0,0,0,176,185,3,26,13,0,177,185,3,28,14,0,178,185,3,30,15,0,179,
        185,3,32,16,0,180,185,3,34,17,0,181,185,3,40,20,0,182,185,3,42,21,
        0,183,185,3,44,22,0,184,176,1,0,0,0,184,177,1,0,0,0,184,178,1,0,
        0,0,184,179,1,0,0,0,184,180,1,0,0,0,184,181,1,0,0,0,184,182,1,0,
        0,0,184,183,1,0,0,0,185,25,1,0,0,0,186,187,3,48,24,0,187,188,5,41,
        0,0,188,27,1,0,0,0,189,190,5,5,0,0,190,191,3,48,24,0,191,197,3,18,
        9,0,192,195,5,6,0,0,193,196,3,18,9,0,194,196,3,28,14,0,195,193,1,
        0,0,0,195,194,1,0,0,0,196,198,1,0,0,0,197,192,1,0,0,0,197,198,1,
        0,0,0,198,29,1,0,0,0,199,200,5,7,0,0,200,201,3,48,24,0,201,202,3,
        18,9,0,202,31,1,0,0,0,203,204,5,8,0,0,204,205,5,53,0,0,205,206,5,
        9,0,0,206,207,3,48,24,0,207,208,5,30,0,0,208,209,3,48,24,0,209,210,
        3,18,9,0,210,33,1,0,0,0,211,212,5,12,0,0,212,213,3,48,24,0,213,218,
        5,46,0,0,214,217,3,36,18,0,215,217,3,38,19,0,216,214,1,0,0,0,216,
        215,1,0,0,0,217,220,1,0,0,0,218,216,1,0,0,0,218,219,1,0,0,0,219,
        221,1,0,0,0,220,218,1,0,0,0,221,222,5,47,0,0,222,35,1,0,0,0,223,
        224,5,13,0,0,224,225,3,46,23,0,225,229,5,43,0,0,226,228,3,24,12,
        0,227,226,1,0,0,0,228,231,1,0,0,0,229,227,1,0,0,0,229,230,1,0,0,
        0,230,37,1,0,0,0,231,229,1,0,0,0,232,233,5,14,0,0,233,237,5,43,0,
        0,234,236,3,24,12,0,235,234,1,0,0,0,236,239,1,0,0,0,237,235,1,0,
        0,0,237,238,1,0,0,0,238,39,1,0,0,0,239,237,1,0,0,0,240,242,5,15,
        0,0,241,243,3,48,24,0,242,241,1,0,0,0,242,243,1,0,0,0,243,244,1,
        0,0,0,244,245,5,41,0,0,245,41,1,0,0,0,246,247,5,10,0,0,247,248,5,
        41,0,0,248,43,1,0,0,0,249,250,5,11,0,0,250,251,5,41,0,0,251,45,1,
        0,0,0,252,253,7,0,0,0,253,47,1,0,0,0,254,255,3,50,25,0,255,49,1,
        0,0,0,256,259,3,52,26,0,257,258,5,39,0,0,258,260,3,50,25,0,259,257,
        1,0,0,0,259,260,1,0,0,0,260,51,1,0,0,0,261,262,6,26,-1,0,262,263,
        3,54,27,0,263,269,1,0,0,0,264,265,10,2,0,0,265,266,5,28,0,0,266,
        268,3,54,27,0,267,264,1,0,0,0,268,271,1,0,0,0,269,267,1,0,0,0,269,
        270,1,0,0,0,270,53,1,0,0,0,271,269,1,0,0,0,272,273,6,27,-1,0,273,
        274,3,56,28,0,274,280,1,0,0,0,275,276,10,2,0,0,276,277,5,27,0,0,
        277,279,3,56,28,0,278,275,1,0,0,0,279,282,1,0,0,0,280,278,1,0,0,
        0,280,281,1,0,0,0,281,55,1,0,0,0,282,280,1,0,0,0,283,286,3,58,29,
        0,284,285,7,1,0,0,285,287,3,58,29,0,286,284,1,0,0,0,286,287,1,0,
        0,0,287,57,1,0,0,0,288,291,3,60,30,0,289,290,7,2,0,0,290,292,3,60,
        30,0,291,289,1,0,0,0,291,292,1,0,0,0,292,59,1,0,0,0,293,294,6,30,
        -1,0,294,295,3,62,31,0,295,301,1,0,0,0,296,297,10,2,0,0,297,298,
        7,3,0,0,298,300,3,62,31,0,299,296,1,0,0,0,300,303,1,0,0,0,301,299,
        1,0,0,0,301,302,1,0,0,0,302,61,1,0,0,0,303,301,1,0,0,0,304,305,6,
        31,-1,0,305,306,3,64,32,0,306,312,1,0,0,0,307,308,10,2,0,0,308,309,
        7,4,0,0,309,311,3,64,32,0,310,307,1,0,0,0,311,314,1,0,0,0,312,310,
        1,0,0,0,312,313,1,0,0,0,313,63,1,0,0,0,314,312,1,0,0,0,315,316,7,
        5,0,0,316,319,3,64,32,0,317,319,3,66,33,0,318,315,1,0,0,0,318,317,
        1,0,0,0,319,65,1,0,0,0,320,321,6,33,-1,0,321,322,3,70,35,0,322,345,
        1,0,0,0,323,324,10,5,0,0,324,325,5,48,0,0,325,326,3,48,24,0,326,
        327,5,49,0,0,327,344,1,0,0,0,328,329,10,4,0,0,329,330,5,40,0,0,330,
        331,5,53,0,0,331,332,5,44,0,0,332,333,3,68,34,0,333,334,5,45,0,0,
        334,344,1,0,0,0,335,336,10,3,0,0,336,337,5,40,0,0,337,344,5,53,0,
        0,338,339,10,2,0,0,339,340,5,44,0,0,340,341,3,68,34,0,341,342,5,
        45,0,0,342,344,1,0,0,0,343,323,1,0,0,0,343,328,1,0,0,0,343,335,1,
        0,0,0,343,338,1,0,0,0,344,347,1,0,0,0,345,343,1,0,0,0,345,346,1,
        0,0,0,346,67,1,0,0,0,347,345,1,0,0,0,348,353,3,48,24,0,349,350,5,
        42,0,0,350,352,3,48,24,0,351,349,1,0,0,0,352,355,1,0,0,0,353,351,
        1,0,0,0,353,354,1,0,0,0,354,357,1,0,0,0,355,353,1,0,0,0,356,348,
        1,0,0,0,356,357,1,0,0,0,357,69,1,0,0,0,358,386,5,51,0,0,359,386,
        5,50,0,0,360,386,5,21,0,0,361,386,5,22,0,0,362,386,5,52,0,0,363,
        364,5,53,0,0,364,365,5,46,0,0,365,366,3,72,36,0,366,367,5,47,0,0,
        367,386,1,0,0,0,368,386,5,53,0,0,369,370,5,44,0,0,370,371,3,48,24,
        0,371,372,5,45,0,0,372,386,1,0,0,0,373,382,5,48,0,0,374,379,3,48,
        24,0,375,376,5,42,0,0,376,378,3,48,24,0,377,375,1,0,0,0,378,381,
        1,0,0,0,379,377,1,0,0,0,379,380,1,0,0,0,380,383,1,0,0,0,381,379,
        1,0,0,0,382,374,1,0,0,0,382,383,1,0,0,0,383,384,1,0,0,0,384,386,
        5,49,0,0,385,358,1,0,0,0,385,359,1,0,0,0,385,360,1,0,0,0,385,361,
        1,0,0,0,385,362,1,0,0,0,385,363,1,0,0,0,385,368,1,0,0,0,385,369,
        1,0,0,0,385,373,1,0,0,0,386,71,1,0,0,0,387,392,3,74,37,0,388,389,
        5,42,0,0,389,391,3,74,37,0,390,388,1,0,0,0,391,394,1,0,0,0,392,390,
        1,0,0,0,392,393,1,0,0,0,393,396,1,0,0,0,394,392,1,0,0,0,395,397,
        5,42,0,0,396,395,1,0,0,0,396,397,1,0,0,0,397,73,1,0,0,0,398,399,
        5,53,0,0,399,400,5,43,0,0,400,401,3,48,24,0,401,75,1,0,0,0,38,79,
        86,99,103,121,130,139,142,152,159,163,168,172,184,195,197,216,218,
        229,237,242,259,269,280,286,291,301,312,318,343,345,353,356,379,
        382,385,392,396
    ]

class MiniRustParser ( Parser ):

    grammarFileName = "MiniRust.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'let'", "'mut'", "'fn'", "'struct'", 
                     "'if'", "'else'", "'while'", "'for'", "'in'", "'break'", 
                     "'continue'", "'switch'", "'case'", "'default'", "'return'", 
                     "'i32'", "'f32'", "'bool'", "'void'", "'string'", "'true'", 
                     "'false'", "'=='", "'!='", "'<='", "'>='", "'&&'", 
                     "'||'", "'->'", "'..'", "'<'", "'>'", "'!'", "'+'", 
                     "'-'", "'*'", "'/'", "'%'", "'='", "'.'", "';'", "','", 
                     "':'", "'('", "')'", "'{'", "'}'", "'['", "']'" ]

    symbolicNames = [ "<INVALID>", "LET", "MUT", "FN", "STRUCT", "IF", "ELSE", 
                      "WHILE", "FOR", "IN", "BREAK", "CONTINUE", "SWITCH", 
                      "CASE", "DEFAULT", "RETURN", "I32", "F32", "BOOL_TYPE", 
                      "VOID", "STRING_TYPE", "TRUE", "FALSE", "EQEQ", "NEQ", 
                      "LEQ", "GEQ", "AND", "OR", "ARROW", "DOTDOT", "LT", 
                      "GT", "NOT", "PLUS", "MINUS", "STAR", "SLASH", "PERCENT", 
                      "ASSIGN", "DOT", "SEMI", "COMMA", "COLON", "LPAREN", 
                      "RPAREN", "LBRACE", "RBRACE", "LBRACKET", "RBRACKET", 
                      "FLOAT_LIT", "INT_LIT", "STRING_LIT", "ID", "WS", 
                      "COMMENT", "ILLEGAL_ESCAPE", "UNCLOSE_STRING", "ERROR_TOKEN" ]

    RULE_program = 0
    RULE_topLevelDecl = 1
    RULE_structDecl = 2
    RULE_fieldList = 3
    RULE_fieldDecl = 4
    RULE_typeSpec = 5
    RULE_funcDecl = 6
    RULE_paramList = 7
    RULE_param = 8
    RULE_block = 9
    RULE_blockItem = 10
    RULE_varDecl = 11
    RULE_statement = 12
    RULE_exprStmt = 13
    RULE_ifStmt = 14
    RULE_whileStmt = 15
    RULE_forStmt = 16
    RULE_switchStmt = 17
    RULE_caseClause = 18
    RULE_defaultClause = 19
    RULE_returnStmt = 20
    RULE_breakStmt = 21
    RULE_continueStmt = 22
    RULE_literal = 23
    RULE_expr = 24
    RULE_assignExpr = 25
    RULE_orExpr = 26
    RULE_andExpr = 27
    RULE_eqExpr = 28
    RULE_relExpr = 29
    RULE_addExpr = 30
    RULE_mulExpr = 31
    RULE_unaryExpr = 32
    RULE_postfixExpr = 33
    RULE_argList = 34
    RULE_atom = 35
    RULE_initList = 36
    RULE_initField = 37

    ruleNames =  [ "program", "topLevelDecl", "structDecl", "fieldList", 
                   "fieldDecl", "typeSpec", "funcDecl", "paramList", "param", 
                   "block", "blockItem", "varDecl", "statement", "exprStmt", 
                   "ifStmt", "whileStmt", "forStmt", "switchStmt", "caseClause", 
                   "defaultClause", "returnStmt", "breakStmt", "continueStmt", 
                   "literal", "expr", "assignExpr", "orExpr", "andExpr", 
                   "eqExpr", "relExpr", "addExpr", "mulExpr", "unaryExpr", 
                   "postfixExpr", "argList", "atom", "initList", "initField" ]

    EOF = Token.EOF
    LET=1
    MUT=2
    FN=3
    STRUCT=4
    IF=5
    ELSE=6
    WHILE=7
    FOR=8
    IN=9
    BREAK=10
    CONTINUE=11
    SWITCH=12
    CASE=13
    DEFAULT=14
    RETURN=15
    I32=16
    F32=17
    BOOL_TYPE=18
    VOID=19
    STRING_TYPE=20
    TRUE=21
    FALSE=22
    EQEQ=23
    NEQ=24
    LEQ=25
    GEQ=26
    AND=27
    OR=28
    ARROW=29
    DOTDOT=30
    LT=31
    GT=32
    NOT=33
    PLUS=34
    MINUS=35
    STAR=36
    SLASH=37
    PERCENT=38
    ASSIGN=39
    DOT=40
    SEMI=41
    COMMA=42
    COLON=43
    LPAREN=44
    RPAREN=45
    LBRACE=46
    RBRACE=47
    LBRACKET=48
    RBRACKET=49
    FLOAT_LIT=50
    INT_LIT=51
    STRING_LIT=52
    ID=53
    WS=54
    COMMENT=55
    ILLEGAL_ESCAPE=56
    UNCLOSE_STRING=57
    ERROR_TOKEN=58

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(MiniRustParser.EOF, 0)

        def topLevelDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.TopLevelDeclContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.TopLevelDeclContext,i)


        def getRuleIndex(self):
            return MiniRustParser.RULE_program

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = MiniRustParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 79
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==3 or _la==4:
                self.state = 76
                self.topLevelDecl()
                self.state = 81
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 82
            self.match(MiniRustParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TopLevelDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def structDecl(self):
            return self.getTypedRuleContext(MiniRustParser.StructDeclContext,0)


        def funcDecl(self):
            return self.getTypedRuleContext(MiniRustParser.FuncDeclContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_topLevelDecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTopLevelDecl" ):
                return visitor.visitTopLevelDecl(self)
            else:
                return visitor.visitChildren(self)




    def topLevelDecl(self):

        localctx = MiniRustParser.TopLevelDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_topLevelDecl)
        try:
            self.state = 86
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [4]:
                self.enterOuterAlt(localctx, 1)
                self.state = 84
                self.structDecl()
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 2)
                self.state = 85
                self.funcDecl()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StructDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRUCT(self):
            return self.getToken(MiniRustParser.STRUCT, 0)

        def ID(self):
            return self.getToken(MiniRustParser.ID, 0)

        def LBRACE(self):
            return self.getToken(MiniRustParser.LBRACE, 0)

        def fieldList(self):
            return self.getTypedRuleContext(MiniRustParser.FieldListContext,0)


        def RBRACE(self):
            return self.getToken(MiniRustParser.RBRACE, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_structDecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStructDecl" ):
                return visitor.visitStructDecl(self)
            else:
                return visitor.visitChildren(self)




    def structDecl(self):

        localctx = MiniRustParser.StructDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_structDecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 88
            self.match(MiniRustParser.STRUCT)
            self.state = 89
            self.match(MiniRustParser.ID)
            self.state = 90
            self.match(MiniRustParser.LBRACE)
            self.state = 91
            self.fieldList()
            self.state = 92
            self.match(MiniRustParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FieldListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def fieldDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.FieldDeclContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.FieldDeclContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(MiniRustParser.COMMA)
            else:
                return self.getToken(MiniRustParser.COMMA, i)

        def getRuleIndex(self):
            return MiniRustParser.RULE_fieldList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldList" ):
                return visitor.visitFieldList(self)
            else:
                return visitor.visitChildren(self)




    def fieldList(self):

        localctx = MiniRustParser.FieldListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_fieldList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 94
            self.fieldDecl()
            self.state = 99
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,2,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 95
                    self.match(MiniRustParser.COMMA)
                    self.state = 96
                    self.fieldDecl() 
                self.state = 101
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)

            self.state = 103
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==42:
                self.state = 102
                self.match(MiniRustParser.COMMA)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FieldDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniRustParser.ID, 0)

        def COLON(self):
            return self.getToken(MiniRustParser.COLON, 0)

        def typeSpec(self):
            return self.getTypedRuleContext(MiniRustParser.TypeSpecContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_fieldDecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldDecl" ):
                return visitor.visitFieldDecl(self)
            else:
                return visitor.visitChildren(self)




    def fieldDecl(self):

        localctx = MiniRustParser.FieldDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_fieldDecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 105
            self.match(MiniRustParser.ID)
            self.state = 106
            self.match(MiniRustParser.COLON)
            self.state = 107
            self.typeSpec()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TypeSpecContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def I32(self):
            return self.getToken(MiniRustParser.I32, 0)

        def F32(self):
            return self.getToken(MiniRustParser.F32, 0)

        def BOOL_TYPE(self):
            return self.getToken(MiniRustParser.BOOL_TYPE, 0)

        def VOID(self):
            return self.getToken(MiniRustParser.VOID, 0)

        def STRING_TYPE(self):
            return self.getToken(MiniRustParser.STRING_TYPE, 0)

        def ID(self):
            return self.getToken(MiniRustParser.ID, 0)

        def LBRACKET(self):
            return self.getToken(MiniRustParser.LBRACKET, 0)

        def typeSpec(self):
            return self.getTypedRuleContext(MiniRustParser.TypeSpecContext,0)


        def SEMI(self):
            return self.getToken(MiniRustParser.SEMI, 0)

        def INT_LIT(self):
            return self.getToken(MiniRustParser.INT_LIT, 0)

        def RBRACKET(self):
            return self.getToken(MiniRustParser.RBRACKET, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_typeSpec

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTypeSpec" ):
                return visitor.visitTypeSpec(self)
            else:
                return visitor.visitChildren(self)




    def typeSpec(self):

        localctx = MiniRustParser.TypeSpecContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_typeSpec)
        try:
            self.state = 121
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [16]:
                self.enterOuterAlt(localctx, 1)
                self.state = 109
                self.match(MiniRustParser.I32)
                pass
            elif token in [17]:
                self.enterOuterAlt(localctx, 2)
                self.state = 110
                self.match(MiniRustParser.F32)
                pass
            elif token in [18]:
                self.enterOuterAlt(localctx, 3)
                self.state = 111
                self.match(MiniRustParser.BOOL_TYPE)
                pass
            elif token in [19]:
                self.enterOuterAlt(localctx, 4)
                self.state = 112
                self.match(MiniRustParser.VOID)
                pass
            elif token in [20]:
                self.enterOuterAlt(localctx, 5)
                self.state = 113
                self.match(MiniRustParser.STRING_TYPE)
                pass
            elif token in [53]:
                self.enterOuterAlt(localctx, 6)
                self.state = 114
                self.match(MiniRustParser.ID)
                pass
            elif token in [48]:
                self.enterOuterAlt(localctx, 7)
                self.state = 115
                self.match(MiniRustParser.LBRACKET)
                self.state = 116
                self.typeSpec()
                self.state = 117
                self.match(MiniRustParser.SEMI)
                self.state = 118
                self.match(MiniRustParser.INT_LIT)
                self.state = 119
                self.match(MiniRustParser.RBRACKET)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FuncDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FN(self):
            return self.getToken(MiniRustParser.FN, 0)

        def ID(self):
            return self.getToken(MiniRustParser.ID, 0)

        def LPAREN(self):
            return self.getToken(MiniRustParser.LPAREN, 0)

        def paramList(self):
            return self.getTypedRuleContext(MiniRustParser.ParamListContext,0)


        def RPAREN(self):
            return self.getToken(MiniRustParser.RPAREN, 0)

        def block(self):
            return self.getTypedRuleContext(MiniRustParser.BlockContext,0)


        def ARROW(self):
            return self.getToken(MiniRustParser.ARROW, 0)

        def typeSpec(self):
            return self.getTypedRuleContext(MiniRustParser.TypeSpecContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_funcDecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncDecl" ):
                return visitor.visitFuncDecl(self)
            else:
                return visitor.visitChildren(self)




    def funcDecl(self):

        localctx = MiniRustParser.FuncDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_funcDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 123
            self.match(MiniRustParser.FN)
            self.state = 124
            self.match(MiniRustParser.ID)
            self.state = 125
            self.match(MiniRustParser.LPAREN)
            self.state = 126
            self.paramList()
            self.state = 127
            self.match(MiniRustParser.RPAREN)
            self.state = 130
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==29:
                self.state = 128
                self.match(MiniRustParser.ARROW)
                self.state = 129
                self.typeSpec()


            self.state = 132
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def param(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.ParamContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.ParamContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(MiniRustParser.COMMA)
            else:
                return self.getToken(MiniRustParser.COMMA, i)

        def getRuleIndex(self):
            return MiniRustParser.RULE_paramList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParamList" ):
                return visitor.visitParamList(self)
            else:
                return visitor.visitChildren(self)




    def paramList(self):

        localctx = MiniRustParser.ParamListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_paramList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 142
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==53:
                self.state = 134
                self.param()
                self.state = 139
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==42:
                    self.state = 135
                    self.match(MiniRustParser.COMMA)
                    self.state = 136
                    self.param()
                    self.state = 141
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniRustParser.ID, 0)

        def COLON(self):
            return self.getToken(MiniRustParser.COLON, 0)

        def typeSpec(self):
            return self.getTypedRuleContext(MiniRustParser.TypeSpecContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_param

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParam" ):
                return visitor.visitParam(self)
            else:
                return visitor.visitChildren(self)




    def param(self):

        localctx = MiniRustParser.ParamContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_param)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 144
            self.match(MiniRustParser.ID)
            self.state = 145
            self.match(MiniRustParser.COLON)
            self.state = 146
            self.typeSpec()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACE(self):
            return self.getToken(MiniRustParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniRustParser.RBRACE, 0)

        def blockItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.BlockItemContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.BlockItemContext,i)


        def getRuleIndex(self):
            return MiniRustParser.RULE_block

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlock" ):
                return visitor.visitBlock(self)
            else:
                return visitor.visitChildren(self)




    def block(self):

        localctx = MiniRustParser.BlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 148
            self.match(MiniRustParser.LBRACE)
            self.state = 152
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 17187608721399202) != 0):
                self.state = 149
                self.blockItem()
                self.state = 154
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 155
            self.match(MiniRustParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def varDecl(self):
            return self.getTypedRuleContext(MiniRustParser.VarDeclContext,0)


        def statement(self):
            return self.getTypedRuleContext(MiniRustParser.StatementContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_blockItem

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlockItem" ):
                return visitor.visitBlockItem(self)
            else:
                return visitor.visitChildren(self)




    def blockItem(self):

        localctx = MiniRustParser.BlockItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_blockItem)
        try:
            self.state = 159
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 157
                self.varDecl()
                pass
            elif token in [5, 7, 8, 10, 11, 12, 15, 21, 22, 33, 35, 44, 48, 50, 51, 52, 53]:
                self.enterOuterAlt(localctx, 2)
                self.state = 158
                self.statement()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VarDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LET(self):
            return self.getToken(MiniRustParser.LET, 0)

        def ID(self):
            return self.getToken(MiniRustParser.ID, 0)

        def SEMI(self):
            return self.getToken(MiniRustParser.SEMI, 0)

        def MUT(self):
            return self.getToken(MiniRustParser.MUT, 0)

        def COLON(self):
            return self.getToken(MiniRustParser.COLON, 0)

        def typeSpec(self):
            return self.getTypedRuleContext(MiniRustParser.TypeSpecContext,0)


        def ASSIGN(self):
            return self.getToken(MiniRustParser.ASSIGN, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniRustParser.ExprContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_varDecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarDecl" ):
                return visitor.visitVarDecl(self)
            else:
                return visitor.visitChildren(self)




    def varDecl(self):

        localctx = MiniRustParser.VarDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_varDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 161
            self.match(MiniRustParser.LET)
            self.state = 163
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==2:
                self.state = 162
                self.match(MiniRustParser.MUT)


            self.state = 165
            self.match(MiniRustParser.ID)
            self.state = 168
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==43:
                self.state = 166
                self.match(MiniRustParser.COLON)
                self.state = 167
                self.typeSpec()


            self.state = 172
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==39:
                self.state = 170
                self.match(MiniRustParser.ASSIGN)
                self.state = 171
                self.expr()


            self.state = 174
            self.match(MiniRustParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def exprStmt(self):
            return self.getTypedRuleContext(MiniRustParser.ExprStmtContext,0)


        def ifStmt(self):
            return self.getTypedRuleContext(MiniRustParser.IfStmtContext,0)


        def whileStmt(self):
            return self.getTypedRuleContext(MiniRustParser.WhileStmtContext,0)


        def forStmt(self):
            return self.getTypedRuleContext(MiniRustParser.ForStmtContext,0)


        def switchStmt(self):
            return self.getTypedRuleContext(MiniRustParser.SwitchStmtContext,0)


        def returnStmt(self):
            return self.getTypedRuleContext(MiniRustParser.ReturnStmtContext,0)


        def breakStmt(self):
            return self.getTypedRuleContext(MiniRustParser.BreakStmtContext,0)


        def continueStmt(self):
            return self.getTypedRuleContext(MiniRustParser.ContinueStmtContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_statement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = MiniRustParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_statement)
        try:
            self.state = 184
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [21, 22, 33, 35, 44, 48, 50, 51, 52, 53]:
                self.enterOuterAlt(localctx, 1)
                self.state = 176
                self.exprStmt()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 2)
                self.state = 177
                self.ifStmt()
                pass
            elif token in [7]:
                self.enterOuterAlt(localctx, 3)
                self.state = 178
                self.whileStmt()
                pass
            elif token in [8]:
                self.enterOuterAlt(localctx, 4)
                self.state = 179
                self.forStmt()
                pass
            elif token in [12]:
                self.enterOuterAlt(localctx, 5)
                self.state = 180
                self.switchStmt()
                pass
            elif token in [15]:
                self.enterOuterAlt(localctx, 6)
                self.state = 181
                self.returnStmt()
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 7)
                self.state = 182
                self.breakStmt()
                pass
            elif token in [11]:
                self.enterOuterAlt(localctx, 8)
                self.state = 183
                self.continueStmt()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(MiniRustParser.ExprContext,0)


        def SEMI(self):
            return self.getToken(MiniRustParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_exprStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprStmt" ):
                return visitor.visitExprStmt(self)
            else:
                return visitor.visitChildren(self)




    def exprStmt(self):

        localctx = MiniRustParser.ExprStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_exprStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 186
            self.expr()
            self.state = 187
            self.match(MiniRustParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(MiniRustParser.IF, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniRustParser.ExprContext,0)


        def block(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.BlockContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.BlockContext,i)


        def ELSE(self):
            return self.getToken(MiniRustParser.ELSE, 0)

        def ifStmt(self):
            return self.getTypedRuleContext(MiniRustParser.IfStmtContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_ifStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfStmt" ):
                return visitor.visitIfStmt(self)
            else:
                return visitor.visitChildren(self)




    def ifStmt(self):

        localctx = MiniRustParser.IfStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_ifStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 189
            self.match(MiniRustParser.IF)
            self.state = 190
            self.expr()
            self.state = 191
            self.block()
            self.state = 197
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==6:
                self.state = 192
                self.match(MiniRustParser.ELSE)
                self.state = 195
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [46]:
                    self.state = 193
                    self.block()
                    pass
                elif token in [5]:
                    self.state = 194
                    self.ifStmt()
                    pass
                else:
                    raise NoViableAltException(self)



        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WhileStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WHILE(self):
            return self.getToken(MiniRustParser.WHILE, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniRustParser.ExprContext,0)


        def block(self):
            return self.getTypedRuleContext(MiniRustParser.BlockContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_whileStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhileStmt" ):
                return visitor.visitWhileStmt(self)
            else:
                return visitor.visitChildren(self)




    def whileStmt(self):

        localctx = MiniRustParser.WhileStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_whileStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 199
            self.match(MiniRustParser.WHILE)
            self.state = 200
            self.expr()
            self.state = 201
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FOR(self):
            return self.getToken(MiniRustParser.FOR, 0)

        def ID(self):
            return self.getToken(MiniRustParser.ID, 0)

        def IN(self):
            return self.getToken(MiniRustParser.IN, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.ExprContext,i)


        def DOTDOT(self):
            return self.getToken(MiniRustParser.DOTDOT, 0)

        def block(self):
            return self.getTypedRuleContext(MiniRustParser.BlockContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_forStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForStmt" ):
                return visitor.visitForStmt(self)
            else:
                return visitor.visitChildren(self)




    def forStmt(self):

        localctx = MiniRustParser.ForStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_forStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 203
            self.match(MiniRustParser.FOR)
            self.state = 204
            self.match(MiniRustParser.ID)
            self.state = 205
            self.match(MiniRustParser.IN)
            self.state = 206
            self.expr()
            self.state = 207
            self.match(MiniRustParser.DOTDOT)
            self.state = 208
            self.expr()
            self.state = 209
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SwitchStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SWITCH(self):
            return self.getToken(MiniRustParser.SWITCH, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniRustParser.ExprContext,0)


        def LBRACE(self):
            return self.getToken(MiniRustParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniRustParser.RBRACE, 0)

        def caseClause(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.CaseClauseContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.CaseClauseContext,i)


        def defaultClause(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.DefaultClauseContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.DefaultClauseContext,i)


        def getRuleIndex(self):
            return MiniRustParser.RULE_switchStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSwitchStmt" ):
                return visitor.visitSwitchStmt(self)
            else:
                return visitor.visitChildren(self)




    def switchStmt(self):

        localctx = MiniRustParser.SwitchStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_switchStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 211
            self.match(MiniRustParser.SWITCH)
            self.state = 212
            self.expr()
            self.state = 213
            self.match(MiniRustParser.LBRACE)
            self.state = 218
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==13 or _la==14:
                self.state = 216
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [13]:
                    self.state = 214
                    self.caseClause()
                    pass
                elif token in [14]:
                    self.state = 215
                    self.defaultClause()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 220
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 221
            self.match(MiniRustParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CaseClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CASE(self):
            return self.getToken(MiniRustParser.CASE, 0)

        def literal(self):
            return self.getTypedRuleContext(MiniRustParser.LiteralContext,0)


        def COLON(self):
            return self.getToken(MiniRustParser.COLON, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.StatementContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.StatementContext,i)


        def getRuleIndex(self):
            return MiniRustParser.RULE_caseClause

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCaseClause" ):
                return visitor.visitCaseClause(self)
            else:
                return visitor.visitChildren(self)




    def caseClause(self):

        localctx = MiniRustParser.CaseClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_caseClause)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 223
            self.match(MiniRustParser.CASE)
            self.state = 224
            self.literal()
            self.state = 225
            self.match(MiniRustParser.COLON)
            self.state = 229
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 17187608721399200) != 0):
                self.state = 226
                self.statement()
                self.state = 231
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DefaultClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DEFAULT(self):
            return self.getToken(MiniRustParser.DEFAULT, 0)

        def COLON(self):
            return self.getToken(MiniRustParser.COLON, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.StatementContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.StatementContext,i)


        def getRuleIndex(self):
            return MiniRustParser.RULE_defaultClause

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefaultClause" ):
                return visitor.visitDefaultClause(self)
            else:
                return visitor.visitChildren(self)




    def defaultClause(self):

        localctx = MiniRustParser.DefaultClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_defaultClause)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 232
            self.match(MiniRustParser.DEFAULT)
            self.state = 233
            self.match(MiniRustParser.COLON)
            self.state = 237
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 17187608721399200) != 0):
                self.state = 234
                self.statement()
                self.state = 239
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReturnStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RETURN(self):
            return self.getToken(MiniRustParser.RETURN, 0)

        def SEMI(self):
            return self.getToken(MiniRustParser.SEMI, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniRustParser.ExprContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_returnStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturnStmt" ):
                return visitor.visitReturnStmt(self)
            else:
                return visitor.visitChildren(self)




    def returnStmt(self):

        localctx = MiniRustParser.ReturnStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_returnStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 240
            self.match(MiniRustParser.RETURN)
            self.state = 242
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 17187608721358848) != 0):
                self.state = 241
                self.expr()


            self.state = 244
            self.match(MiniRustParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BreakStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BREAK(self):
            return self.getToken(MiniRustParser.BREAK, 0)

        def SEMI(self):
            return self.getToken(MiniRustParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_breakStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBreakStmt" ):
                return visitor.visitBreakStmt(self)
            else:
                return visitor.visitChildren(self)




    def breakStmt(self):

        localctx = MiniRustParser.BreakStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_breakStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 246
            self.match(MiniRustParser.BREAK)
            self.state = 247
            self.match(MiniRustParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ContinueStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONTINUE(self):
            return self.getToken(MiniRustParser.CONTINUE, 0)

        def SEMI(self):
            return self.getToken(MiniRustParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_continueStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitContinueStmt" ):
                return visitor.visitContinueStmt(self)
            else:
                return visitor.visitChildren(self)




    def continueStmt(self):

        localctx = MiniRustParser.ContinueStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_continueStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 249
            self.match(MiniRustParser.CONTINUE)
            self.state = 250
            self.match(MiniRustParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT_LIT(self):
            return self.getToken(MiniRustParser.INT_LIT, 0)

        def FLOAT_LIT(self):
            return self.getToken(MiniRustParser.FLOAT_LIT, 0)

        def TRUE(self):
            return self.getToken(MiniRustParser.TRUE, 0)

        def FALSE(self):
            return self.getToken(MiniRustParser.FALSE, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_literal

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLiteral" ):
                return visitor.visitLiteral(self)
            else:
                return visitor.visitChildren(self)




    def literal(self):

        localctx = MiniRustParser.LiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_literal)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 252
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 3377699726819328) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def assignExpr(self):
            return self.getTypedRuleContext(MiniRustParser.AssignExprContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_expr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)




    def expr(self):

        localctx = MiniRustParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_expr)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 254
            self.assignExpr()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def orExpr(self):
            return self.getTypedRuleContext(MiniRustParser.OrExprContext,0)


        def ASSIGN(self):
            return self.getToken(MiniRustParser.ASSIGN, 0)

        def assignExpr(self):
            return self.getTypedRuleContext(MiniRustParser.AssignExprContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_assignExpr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignExpr" ):
                return visitor.visitAssignExpr(self)
            else:
                return visitor.visitChildren(self)




    def assignExpr(self):

        localctx = MiniRustParser.AssignExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_assignExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 256
            self.orExpr(0)
            self.state = 259
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==39:
                self.state = 257
                self.match(MiniRustParser.ASSIGN)
                self.state = 258
                self.assignExpr()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OrExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def andExpr(self):
            return self.getTypedRuleContext(MiniRustParser.AndExprContext,0)


        def orExpr(self):
            return self.getTypedRuleContext(MiniRustParser.OrExprContext,0)


        def OR(self):
            return self.getToken(MiniRustParser.OR, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_orExpr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrExpr" ):
                return visitor.visitOrExpr(self)
            else:
                return visitor.visitChildren(self)



    def orExpr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniRustParser.OrExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 52
        self.enterRecursionRule(localctx, 52, self.RULE_orExpr, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 262
            self.andExpr(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 269
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,22,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = MiniRustParser.OrExprContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_orExpr)
                    self.state = 264
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 265
                    self.match(MiniRustParser.OR)
                    self.state = 266
                    self.andExpr(0) 
                self.state = 271
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,22,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class AndExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def eqExpr(self):
            return self.getTypedRuleContext(MiniRustParser.EqExprContext,0)


        def andExpr(self):
            return self.getTypedRuleContext(MiniRustParser.AndExprContext,0)


        def AND(self):
            return self.getToken(MiniRustParser.AND, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_andExpr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndExpr" ):
                return visitor.visitAndExpr(self)
            else:
                return visitor.visitChildren(self)



    def andExpr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniRustParser.AndExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 54
        self.enterRecursionRule(localctx, 54, self.RULE_andExpr, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 273
            self.eqExpr()
            self._ctx.stop = self._input.LT(-1)
            self.state = 280
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,23,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = MiniRustParser.AndExprContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_andExpr)
                    self.state = 275
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 276
                    self.match(MiniRustParser.AND)
                    self.state = 277
                    self.eqExpr() 
                self.state = 282
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,23,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class EqExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def relExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.RelExprContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.RelExprContext,i)


        def EQEQ(self):
            return self.getToken(MiniRustParser.EQEQ, 0)

        def NEQ(self):
            return self.getToken(MiniRustParser.NEQ, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_eqExpr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEqExpr" ):
                return visitor.visitEqExpr(self)
            else:
                return visitor.visitChildren(self)




    def eqExpr(self):

        localctx = MiniRustParser.EqExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_eqExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 283
            self.relExpr()
            self.state = 286
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,24,self._ctx)
            if la_ == 1:
                self.state = 284
                _la = self._input.LA(1)
                if not(_la==23 or _la==24):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 285
                self.relExpr()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RelExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def addExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.AddExprContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.AddExprContext,i)


        def LT(self):
            return self.getToken(MiniRustParser.LT, 0)

        def LEQ(self):
            return self.getToken(MiniRustParser.LEQ, 0)

        def GT(self):
            return self.getToken(MiniRustParser.GT, 0)

        def GEQ(self):
            return self.getToken(MiniRustParser.GEQ, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_relExpr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelExpr" ):
                return visitor.visitRelExpr(self)
            else:
                return visitor.visitChildren(self)




    def relExpr(self):

        localctx = MiniRustParser.RelExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 58, self.RULE_relExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 288
            self.addExpr(0)
            self.state = 291
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,25,self._ctx)
            if la_ == 1:
                self.state = 289
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 6543114240) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 290
                self.addExpr(0)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AddExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def mulExpr(self):
            return self.getTypedRuleContext(MiniRustParser.MulExprContext,0)


        def addExpr(self):
            return self.getTypedRuleContext(MiniRustParser.AddExprContext,0)


        def PLUS(self):
            return self.getToken(MiniRustParser.PLUS, 0)

        def MINUS(self):
            return self.getToken(MiniRustParser.MINUS, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_addExpr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddExpr" ):
                return visitor.visitAddExpr(self)
            else:
                return visitor.visitChildren(self)



    def addExpr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniRustParser.AddExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 60
        self.enterRecursionRule(localctx, 60, self.RULE_addExpr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 294
            self.mulExpr(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 301
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,26,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = MiniRustParser.AddExprContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_addExpr)
                    self.state = 296
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 297
                    _la = self._input.LA(1)
                    if not(_la==34 or _la==35):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 298
                    self.mulExpr(0) 
                self.state = 303
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,26,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class MulExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unaryExpr(self):
            return self.getTypedRuleContext(MiniRustParser.UnaryExprContext,0)


        def mulExpr(self):
            return self.getTypedRuleContext(MiniRustParser.MulExprContext,0)


        def STAR(self):
            return self.getToken(MiniRustParser.STAR, 0)

        def SLASH(self):
            return self.getToken(MiniRustParser.SLASH, 0)

        def PERCENT(self):
            return self.getToken(MiniRustParser.PERCENT, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_mulExpr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulExpr" ):
                return visitor.visitMulExpr(self)
            else:
                return visitor.visitChildren(self)



    def mulExpr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniRustParser.MulExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 62
        self.enterRecursionRule(localctx, 62, self.RULE_mulExpr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 305
            self.unaryExpr()
            self._ctx.stop = self._input.LT(-1)
            self.state = 312
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,27,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = MiniRustParser.MulExprContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_mulExpr)
                    self.state = 307
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 308
                    _la = self._input.LA(1)
                    if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 481036337152) != 0)):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 309
                    self.unaryExpr() 
                self.state = 314
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,27,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class UnaryExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unaryExpr(self):
            return self.getTypedRuleContext(MiniRustParser.UnaryExprContext,0)


        def MINUS(self):
            return self.getToken(MiniRustParser.MINUS, 0)

        def NOT(self):
            return self.getToken(MiniRustParser.NOT, 0)

        def postfixExpr(self):
            return self.getTypedRuleContext(MiniRustParser.PostfixExprContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_unaryExpr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnaryExpr" ):
                return visitor.visitUnaryExpr(self)
            else:
                return visitor.visitChildren(self)




    def unaryExpr(self):

        localctx = MiniRustParser.UnaryExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 64, self.RULE_unaryExpr)
        self._la = 0 # Token type
        try:
            self.state = 318
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [33, 35]:
                self.enterOuterAlt(localctx, 1)
                self.state = 315
                _la = self._input.LA(1)
                if not(_la==33 or _la==35):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 316
                self.unaryExpr()
                pass
            elif token in [21, 22, 44, 48, 50, 51, 52, 53]:
                self.enterOuterAlt(localctx, 2)
                self.state = 317
                self.postfixExpr(0)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PostfixExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atom(self):
            return self.getTypedRuleContext(MiniRustParser.AtomContext,0)


        def postfixExpr(self):
            return self.getTypedRuleContext(MiniRustParser.PostfixExprContext,0)


        def LBRACKET(self):
            return self.getToken(MiniRustParser.LBRACKET, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniRustParser.ExprContext,0)


        def RBRACKET(self):
            return self.getToken(MiniRustParser.RBRACKET, 0)

        def DOT(self):
            return self.getToken(MiniRustParser.DOT, 0)

        def ID(self):
            return self.getToken(MiniRustParser.ID, 0)

        def LPAREN(self):
            return self.getToken(MiniRustParser.LPAREN, 0)

        def argList(self):
            return self.getTypedRuleContext(MiniRustParser.ArgListContext,0)


        def RPAREN(self):
            return self.getToken(MiniRustParser.RPAREN, 0)

        def getRuleIndex(self):
            return MiniRustParser.RULE_postfixExpr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPostfixExpr" ):
                return visitor.visitPostfixExpr(self)
            else:
                return visitor.visitChildren(self)



    def postfixExpr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniRustParser.PostfixExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 66
        self.enterRecursionRule(localctx, 66, self.RULE_postfixExpr, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 321
            self.atom()
            self._ctx.stop = self._input.LT(-1)
            self.state = 345
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,30,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 343
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,29,self._ctx)
                    if la_ == 1:
                        localctx = MiniRustParser.PostfixExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_postfixExpr)
                        self.state = 323
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 324
                        self.match(MiniRustParser.LBRACKET)
                        self.state = 325
                        self.expr()
                        self.state = 326
                        self.match(MiniRustParser.RBRACKET)
                        pass

                    elif la_ == 2:
                        localctx = MiniRustParser.PostfixExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_postfixExpr)
                        self.state = 328
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 329
                        self.match(MiniRustParser.DOT)
                        self.state = 330
                        self.match(MiniRustParser.ID)
                        self.state = 331
                        self.match(MiniRustParser.LPAREN)
                        self.state = 332
                        self.argList()
                        self.state = 333
                        self.match(MiniRustParser.RPAREN)
                        pass

                    elif la_ == 3:
                        localctx = MiniRustParser.PostfixExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_postfixExpr)
                        self.state = 335
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 336
                        self.match(MiniRustParser.DOT)
                        self.state = 337
                        self.match(MiniRustParser.ID)
                        pass

                    elif la_ == 4:
                        localctx = MiniRustParser.PostfixExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_postfixExpr)
                        self.state = 338
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 339
                        self.match(MiniRustParser.LPAREN)
                        self.state = 340
                        self.argList()
                        self.state = 341
                        self.match(MiniRustParser.RPAREN)
                        pass

             
                self.state = 347
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,30,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ArgListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.ExprContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(MiniRustParser.COMMA)
            else:
                return self.getToken(MiniRustParser.COMMA, i)

        def getRuleIndex(self):
            return MiniRustParser.RULE_argList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgList" ):
                return visitor.visitArgList(self)
            else:
                return visitor.visitChildren(self)




    def argList(self):

        localctx = MiniRustParser.ArgListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 68, self.RULE_argList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 356
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 17187608721358848) != 0):
                self.state = 348
                self.expr()
                self.state = 353
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==42:
                    self.state = 349
                    self.match(MiniRustParser.COMMA)
                    self.state = 350
                    self.expr()
                    self.state = 355
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AtomContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT_LIT(self):
            return self.getToken(MiniRustParser.INT_LIT, 0)

        def FLOAT_LIT(self):
            return self.getToken(MiniRustParser.FLOAT_LIT, 0)

        def TRUE(self):
            return self.getToken(MiniRustParser.TRUE, 0)

        def FALSE(self):
            return self.getToken(MiniRustParser.FALSE, 0)

        def STRING_LIT(self):
            return self.getToken(MiniRustParser.STRING_LIT, 0)

        def ID(self):
            return self.getToken(MiniRustParser.ID, 0)

        def LBRACE(self):
            return self.getToken(MiniRustParser.LBRACE, 0)

        def initList(self):
            return self.getTypedRuleContext(MiniRustParser.InitListContext,0)


        def RBRACE(self):
            return self.getToken(MiniRustParser.RBRACE, 0)

        def LPAREN(self):
            return self.getToken(MiniRustParser.LPAREN, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.ExprContext,i)


        def RPAREN(self):
            return self.getToken(MiniRustParser.RPAREN, 0)

        def LBRACKET(self):
            return self.getToken(MiniRustParser.LBRACKET, 0)

        def RBRACKET(self):
            return self.getToken(MiniRustParser.RBRACKET, 0)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(MiniRustParser.COMMA)
            else:
                return self.getToken(MiniRustParser.COMMA, i)

        def getRuleIndex(self):
            return MiniRustParser.RULE_atom

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtom" ):
                return visitor.visitAtom(self)
            else:
                return visitor.visitChildren(self)




    def atom(self):

        localctx = MiniRustParser.AtomContext(self, self._ctx, self.state)
        self.enterRule(localctx, 70, self.RULE_atom)
        self._la = 0 # Token type
        try:
            self.state = 385
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,35,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 358
                self.match(MiniRustParser.INT_LIT)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 359
                self.match(MiniRustParser.FLOAT_LIT)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 360
                self.match(MiniRustParser.TRUE)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 361
                self.match(MiniRustParser.FALSE)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 362
                self.match(MiniRustParser.STRING_LIT)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 363
                self.match(MiniRustParser.ID)
                self.state = 364
                self.match(MiniRustParser.LBRACE)
                self.state = 365
                self.initList()
                self.state = 366
                self.match(MiniRustParser.RBRACE)
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 368
                self.match(MiniRustParser.ID)
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 369
                self.match(MiniRustParser.LPAREN)
                self.state = 370
                self.expr()
                self.state = 371
                self.match(MiniRustParser.RPAREN)
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 373
                self.match(MiniRustParser.LBRACKET)
                self.state = 382
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 17187608721358848) != 0):
                    self.state = 374
                    self.expr()
                    self.state = 379
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while _la==42:
                        self.state = 375
                        self.match(MiniRustParser.COMMA)
                        self.state = 376
                        self.expr()
                        self.state = 381
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)



                self.state = 384
                self.match(MiniRustParser.RBRACKET)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InitListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def initField(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniRustParser.InitFieldContext)
            else:
                return self.getTypedRuleContext(MiniRustParser.InitFieldContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(MiniRustParser.COMMA)
            else:
                return self.getToken(MiniRustParser.COMMA, i)

        def getRuleIndex(self):
            return MiniRustParser.RULE_initList

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInitList" ):
                return visitor.visitInitList(self)
            else:
                return visitor.visitChildren(self)




    def initList(self):

        localctx = MiniRustParser.InitListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 72, self.RULE_initList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 387
            self.initField()
            self.state = 392
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,36,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 388
                    self.match(MiniRustParser.COMMA)
                    self.state = 389
                    self.initField() 
                self.state = 394
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,36,self._ctx)

            self.state = 396
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==42:
                self.state = 395
                self.match(MiniRustParser.COMMA)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InitFieldContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniRustParser.ID, 0)

        def COLON(self):
            return self.getToken(MiniRustParser.COLON, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniRustParser.ExprContext,0)


        def getRuleIndex(self):
            return MiniRustParser.RULE_initField

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInitField" ):
                return visitor.visitInitField(self)
            else:
                return visitor.visitChildren(self)




    def initField(self):

        localctx = MiniRustParser.InitFieldContext(self, self._ctx, self.state)
        self.enterRule(localctx, 74, self.RULE_initField)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 398
            self.match(MiniRustParser.ID)
            self.state = 399
            self.match(MiniRustParser.COLON)
            self.state = 400
            self.expr()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[26] = self.orExpr_sempred
        self._predicates[27] = self.andExpr_sempred
        self._predicates[30] = self.addExpr_sempred
        self._predicates[31] = self.mulExpr_sempred
        self._predicates[33] = self.postfixExpr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def orExpr_sempred(self, localctx:OrExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 2)
         

    def andExpr_sempred(self, localctx:AndExprContext, predIndex:int):
            if predIndex == 1:
                return self.precpred(self._ctx, 2)
         

    def addExpr_sempred(self, localctx:AddExprContext, predIndex:int):
            if predIndex == 2:
                return self.precpred(self._ctx, 2)
         

    def mulExpr_sempred(self, localctx:MulExprContext, predIndex:int):
            if predIndex == 3:
                return self.precpred(self._ctx, 2)
         

    def postfixExpr_sempred(self, localctx:PostfixExprContext, predIndex:int):
            if predIndex == 4:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 5:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 6:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 7:
                return self.precpred(self._ctx, 2)
         




