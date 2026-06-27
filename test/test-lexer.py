import pytest
from TestUtils import TestLexer

def test_101():
    # Keyword fn
    TestLexer.checkLexer("fn", "fn")

def test_102():
    # Identifiers main and print
    TestLexer.checkLexer("main print", "main, print")

def test_103():
    # Punctuators: parentheses, braces, semicolon
    TestLexer.checkLexer("() {};", "(, ), {, }, ;")

def test_104():
    # Integer literal
    TestLexer.checkLexer("1", "1")

def test_105():
    # Full minimum program token sequence
    TestLexer.checkLexer("fn main() { print(1); }", "fn, main, (, ), {, print, (, 1, ), ;, }")

# --- Keywords ---

def test_106():
    TestLexer.checkLexer("let", "let")

def test_107():
    TestLexer.checkLexer("mut", "mut")

def test_108():
    TestLexer.checkLexer("struct", "struct")

def test_109():
    TestLexer.checkLexer("if", "if")

def test_110():
    TestLexer.checkLexer("else", "else")

def test_111():
    TestLexer.checkLexer("while", "while")

def test_112():
    TestLexer.checkLexer("for", "for")

def test_113():
    TestLexer.checkLexer("in", "in")

def test_114():
    TestLexer.checkLexer("break", "break")

def test_115():
    TestLexer.checkLexer("continue", "continue")

def test_116():
    TestLexer.checkLexer("return", "return")

def test_117():
    TestLexer.checkLexer("switch", "switch")

def test_118():
    TestLexer.checkLexer("case", "case")

def test_119():
    TestLexer.checkLexer("default", "default")

def test_120():
    TestLexer.checkLexer("i32 f32 bool void string", "i32, f32, bool, void, string")

def test_121():
    TestLexer.checkLexer("true false", "true, false")

# --- Identifiers ---

def test_122():
    TestLexer.checkLexer("abc", "abc")

def test_123():
    TestLexer.checkLexer("abc123", "abc123")

def test_124():
    TestLexer.checkLexer("_private", "_private")

def test_125():
    TestLexer.checkLexer("__underscore__", "__underscore__")

def test_126():
    TestLexer.checkLexer("camelCase", "camelCase")

def test_127():
    TestLexer.checkLexer("snake_case_var", "snake_case_var")

def test_128():
    # Keyword prefix is not an identifier
    TestLexer.checkLexer("letter", "letter")

def test_129():
    # Digit cannot start identifier → digit is INT_LIT, rest is ID
    TestLexer.checkLexer("1abc", "1, abc")

def test_130():
    # Multiple identifiers
    TestLexer.checkLexer("x y z", "x, y, z")

# --- Integer literals ---

def test_131():
    TestLexer.checkLexer("0", "0")

def test_132():
    TestLexer.checkLexer("42", "42")

def test_133():
    TestLexer.checkLexer("1000000", "1000000")

def test_134():
    # Multiple integers
    TestLexer.checkLexer("1 2 3", "1, 2, 3")

def test_135():
    # Integer in expression context
    TestLexer.checkLexer("100+200", "100, +, 200")

# --- Float literals ---

def test_136():
    TestLexer.checkLexer("3.14", "3.14")

def test_137():
    TestLexer.checkLexer("0.0", "0.0")

def test_138():
    TestLexer.checkLexer("1.5e10", "1.5e10")

def test_139():
    TestLexer.checkLexer("2.0E-3", "2.0E-3")

def test_140():
    TestLexer.checkLexer("9.99e+99", "9.99e+99")

def test_141():
    # Float without decimal part but with exponent
    TestLexer.checkLexer("5e2", "5e2")

def test_142():
    # Dot without trailing digits → INT + DOT (not float)
    TestLexer.checkLexer("5.", "5, .")

# --- String literals ---

def test_143():
    TestLexer.checkLexer('"hello"', "hello")

def test_144():
    TestLexer.checkLexer('"world"', "world")

def test_145():
    # Empty string
    TestLexer.checkLexer('""', "")

def test_146():
    # Escape newline: \n in source -> actual newline in token text
    TestLexer.checkLexer(r'"line\n"', "line\n")

def test_147():
    # Escape tab: \t in source -> actual tab in token text
    TestLexer.checkLexer(r'"tab\there"', "tab\there")

def test_148():
    # Escape backslash: \\ in source -> single backslash in token text
    TestLexer.checkLexer(r'"back\\slash"', "back\\slash")

def test_149():
    # Escape quote: \" in source -> double-quote in token text
    TestLexer.checkLexer(r'"say \"hi\""', 'say "hi"')

def test_150():
    # Illegal escape
    TestLexer.checkLexer(r'"bad\q"', r"Illegal Escape In String: bad\q")

def test_151():
    # Unclosed string (no closing quote)
    TestLexer.checkLexer('"unclosed', "Unclosed String: unclosed")

def test_152():
    # Unclosed string with newline
    TestLexer.checkLexer('"abc\n', "Unclosed String: abc")

# --- Operators ---

def test_153():
    TestLexer.checkLexer("+", "+")

def test_154():
    TestLexer.checkLexer("-", "-")

def test_155():
    TestLexer.checkLexer("*", "*")

def test_156():
    TestLexer.checkLexer("/", "/")

def test_157():
    TestLexer.checkLexer("%", "%")

def test_158():
    TestLexer.checkLexer("=", "=")

def test_159():
    TestLexer.checkLexer("==", "==")

def test_160():
    TestLexer.checkLexer("!=", "!=")

def test_161():
    TestLexer.checkLexer("<", "<")

def test_162():
    TestLexer.checkLexer(">", ">")

def test_163():
    TestLexer.checkLexer("<=", "<=")

def test_164():
    TestLexer.checkLexer(">=", ">=")

def test_165():
    TestLexer.checkLexer("&&", "&&")

def test_166():
    TestLexer.checkLexer("||", "||")

def test_167():
    TestLexer.checkLexer("!", "!")

def test_168():
    TestLexer.checkLexer("->", "->")

def test_169():
    TestLexer.checkLexer("..", "..")

def test_170():
    TestLexer.checkLexer(".", ".")

# --- Separators / Punctuation ---

def test_171():
    TestLexer.checkLexer(";", ";")

def test_172():
    TestLexer.checkLexer(",", ",")

def test_173():
    TestLexer.checkLexer(":", ":")

def test_174():
    TestLexer.checkLexer("()", "(, )")

def test_175():
    TestLexer.checkLexer("{}", "{, }")

def test_176():
    TestLexer.checkLexer("[]", "[, ]")

# --- Comments ---

def test_177():
    # Line comment skipped
    TestLexer.checkLexer("// this is a comment\n42", "42")

def test_178():
    # Block comment skipped
    TestLexer.checkLexer("/* block */ 1", "1")

def test_179():
    # Inline comment between tokens
    TestLexer.checkLexer("a /* mid */ b", "a, b")

def test_180():
    # Multi-line block comment
    TestLexer.checkLexer("x /* line1\nline2 */ y", "x, y")

# --- Whitespace skipped ---

def test_181():
    TestLexer.checkLexer("   \t  \n  ", "")

def test_182():
    TestLexer.checkLexer("a   b", "a, b")

# --- Error tokens ---

def test_183():
    TestLexer.checkLexer("@", "Error Token @")

def test_184():
    TestLexer.checkLexer("#", "Error Token #")

def test_185():
    TestLexer.checkLexer("$", "Error Token $")

def test_186():
    TestLexer.checkLexer("^", "Error Token ^")

def test_187():
    TestLexer.checkLexer("&", "Error Token &")

def test_188():
    TestLexer.checkLexer("|", "Error Token |")

def test_189():
    TestLexer.checkLexer("~", "Error Token ~")

# --- Mixed / compound scenarios ---

def test_190():
    # let declaration tokens
    TestLexer.checkLexer("let x: i32 = 5;", "let, x, :, i32, =, 5, ;")

def test_191():
    # struct keyword followed by name and brace
    TestLexer.checkLexer("struct Point {", "struct, Point, {")

def test_192():
    # Function signature tokens
    TestLexer.checkLexer("fn add(a: i32) -> i32", "fn, add, (, a, :, i32, ), ->, i32")

def test_193():
    # Boolean expression
    TestLexer.checkLexer("true && false", "true, &&, false")

def test_194():
    # Comparison operators
    TestLexer.checkLexer("a == b != c", "a, ==, b, !=, c")

def test_195():
    # Range operator
    TestLexer.checkLexer("0..10", "0, .., 10")

def test_196():
    # Array type tokens
    TestLexer.checkLexer("[i32; 5]", "[, i32, ;, 5, ]")

def test_197():
    # Keyword mut in let
    TestLexer.checkLexer("let mut count = 0;", "let, mut, count, =, 0, ;")

def test_198():
    # Negative number (minus + int)
    TestLexer.checkLexer("-42", "-, 42")

def test_199():
    # Chained field access tokens
    TestLexer.checkLexer("obj.field", "obj, ., field")

def test_200():
    # Unary not and equality
    TestLexer.checkLexer("!done == false", "!, done, ==, false")

# --- Tests for fixes: UNCLOSE_STRING and backslash edge cases ---

def test_201():
    # UNCLOSE_STRING strips trailing newline (was bug: returned "12\n")
    TestLexer.checkLexer('"12\n', "Unclosed String: 12")

def test_202():
    # UNCLOSE_STRING strips trailing carriage return
    TestLexer.checkLexer('"12\r', "Unclosed String: 12")

def test_203():
    # Backslash followed by newline -> UNCLOSE_STRING, not ILLEGAL_ESCAPE
    TestLexer.checkLexer('"abc\\\n', "Unclosed String: abc\\")

def test_204():
    # Backslash followed by carriage return -> UNCLOSE_STRING, not ILLEGAL_ESCAPE
    TestLexer.checkLexer('"abc\\\r', "Unclosed String: abc\\")

def test_205():
    # Backslash at EOF (no closing quote, no newline) -> UNCLOSE_STRING
    TestLexer.checkLexer('"hello\\', "Unclosed String: hello\\")

def test_206():
    # ILLEGAL_ESCAPE still triggered for bad escape chars (not newline/CR)
    TestLexer.checkLexer(r'"bad\x"', "Illegal Escape In String: bad\\x")

def test_207():
    # Backslash + newline after valid content -> UNCLOSE_STRING, content preserved
    TestLexer.checkLexer('"hello world\\\n', "Unclosed String: hello world\\")

def test_208():
    # STRING_LIT: \" in source -> actual double-quote in token text
    TestLexer.checkLexer(r'"say \"hi\""', 'say "hi"')

def test_209():
    # STRING_LIT: \n in source -> actual newline character in token text
    TestLexer.checkLexer(r'"line\n"', "line\n")

def test_210():
    # STRING_LIT: \\ in source -> single backslash in token text
    TestLexer.checkLexer(r'"back\\slash"', "back\\slash")
