import pytest
from TestUtils import TestParser

def test_201():
    # Missing function name
    TestParser.checkParser("fn() { print(1); }", 1)

def test_202():
    # Missing parameter parentheses
    TestParser.checkParser("fn main { print(1); }", 1)

def test_203():
    # Missing body block braces
    TestParser.checkParser("fn main() print(1);", 1)

def test_204():
    # Missing statement semicolon
    TestParser.checkParser("fn main() { print(1) }", 1)

def test_205():
    # Missing fn keyword
    TestParser.checkParser("main() { print(1); }", 1)

# --- Struct declaration errors ---

def test_206():
    TestParser.checkParser("struct {}", 1)

def test_207():
    TestParser.checkParser("struct Point { x i32 }", 1)

def test_208():
    TestParser.checkParser("struct Point { x: }", 1)

def test_209():
    TestParser.checkParser("struct Point {}", 1)

def test_210():
    TestParser.checkParser("struct Point { x: i32; y: f32 }", 1)

def test_211():
    TestParser.checkParser("struct Point {\n    x: i32\n    y: f32\n}", 3)

def test_212():
    TestParser.checkParser("struct Point { x: i32", 1)

def test_213():
    TestParser.checkParser("struct Point { x: 42 }", 1)

def test_214():
    TestParser.checkParser("struct Point { x: i32, y: }", 1)

def test_215():
    TestParser.checkParser("struct A {\n    x i32\n}", 2)

# --- Function declaration errors ---

def test_216():
    TestParser.checkParser("fn () {}", 1)

def test_217():
    TestParser.checkParser("fn main {}", 1)

def test_218():
    TestParser.checkParser("fn main( {}", 1)

def test_219():
    TestParser.checkParser("fn main(x) {}", 1)

def test_220():
    TestParser.checkParser("fn main(x:) {}", 1)

def test_221():
    TestParser.checkParser("fn main() -> {}", 1)

def test_222():
    TestParser.checkParser("fn main() -> i32", 1)

def test_223():
    TestParser.checkParser("fn main()", 1)

def test_224():
    TestParser.checkParser("fn add(a: i32, b:) {}", 1)

def test_225():
    TestParser.checkParser("fn add(a: i32 b: i32) {}", 1)

def test_226():
    TestParser.checkParser("fn add(\n    a i32\n) {}", 2)

def test_227():
    TestParser.checkParser("fn f(: i32) {}", 1)

def test_228():
    TestParser.checkParser("fn f(x: , y: i32) {}", 1)

def test_229():
    TestParser.checkParser("fn struct() {}", 1)

def test_230():
    TestParser.checkParser("struct fn { x: i32 }", 1)

# --- Block / variable declaration errors ---

def test_231():
    TestParser.checkParser("fn main() { let ; }", 1)

def test_232():
    TestParser.checkParser("fn main() { let x }", 1)

def test_233():
    TestParser.checkParser("fn main() { let x: ; }", 1)

def test_234():
    TestParser.checkParser("fn main() { let x = ; }", 1)

def test_235():
    TestParser.checkParser("fn main() { let x: i32 = ; }", 1)

def test_236():
    TestParser.checkParser("fn main() { let x: 42 = 5; }", 1)

def test_237():
    TestParser.checkParser("fn main() { let x = 1;", 1)

def test_238():
    TestParser.checkParser("fn main() {\n    let x = 1\n}", 3)

# --- if / else errors ---

def test_239():
    TestParser.checkParser("fn main() { if {} }", 1)

def test_240():
    TestParser.checkParser("fn main() { if true }", 1)

def test_241():
    TestParser.checkParser("fn main() { if true {} else }", 1)

def test_242():
    TestParser.checkParser("fn main() { if true {}\n    else\n}", 3)

def test_243():
    TestParser.checkParser("fn main() {\n    if true {}\n    else 5;\n}", 3)

# --- while errors ---

def test_244():
    TestParser.checkParser("fn main() { while {} }", 1)

def test_245():
    TestParser.checkParser("fn main() { while true }", 1)

def test_246():
    TestParser.checkParser("fn main() {\n    while {}\n}", 2)

# --- for errors ---

def test_247():
    TestParser.checkParser("fn main() { for in 0..10 {} }", 1)

def test_248():
    TestParser.checkParser("fn main() { for x 0..10 {} }", 1)

def test_249():
    TestParser.checkParser("fn main() { for x in 0 10 {} }", 1)

def test_250():
    TestParser.checkParser("fn main() { for x in 0.. {} }", 1)

def test_251():
    TestParser.checkParser("fn main() { for x in {} }", 1)

def test_252():
    TestParser.checkParser("fn main() { for x in 0..10 }", 1)

def test_253():
    TestParser.checkParser("fn main() {\n    for i in 0 10 {}\n}", 2)

# --- switch errors ---

def test_254():
    TestParser.checkParser("fn main() { switch {} }", 1)

def test_255():
    TestParser.checkParser("fn main() { switch x { case: } }", 1)

def test_256():
    TestParser.checkParser("fn main() { switch x { case 1 } }", 1)

def test_257():
    TestParser.checkParser("fn main() { switch x { default } }", 1)

# --- return / break / continue errors ---

def test_258():
    TestParser.checkParser("fn main() { return }", 1)

def test_259():
    TestParser.checkParser("fn main() { break }", 1)

def test_260():
    TestParser.checkParser("fn main() { continue }", 1)

def test_261():
    TestParser.checkParser("fn main() {\n    while true {\n        break\n    }\n}", 4)

def test_262():
    TestParser.checkParser("fn f() -> i32 {\n    return 1\n}", 3)

# --- Expression errors ---

def test_263():
    TestParser.checkParser("fn main() { let x = 1 + ; }", 1)

def test_264():
    TestParser.checkParser("fn main() { let x = (1 + 2; }", 1)

def test_265():
    TestParser.checkParser("fn main() { let x = [1, 2; }", 1)

def test_266():
    TestParser.checkParser("fn main() { x = ; }", 1)

def test_267():
    TestParser.checkParser("fn main() { let x = 1 ++ 2; }", 1)

def test_268():
    TestParser.checkParser("fn main() {\n    let x = 1 +\n;}", 3)

# --- Invalid top-level constructs ---

def test_269():
    TestParser.checkParser("let x = 5;", 1)

def test_270():
    TestParser.checkParser("x = 5;", 1)

def test_271():
    TestParser.checkParser("if true {}", 1)

def test_272():
    TestParser.checkParser(";", 1)

def test_273():
    TestParser.checkParser("fn main() {} extra", 1)

# --- Type annotation errors ---

def test_274():
    TestParser.checkParser("fn f(x: [i32; a]) {}", 1)

def test_275():
    TestParser.checkParser("fn f(x: [i32; 5) {}", 1)

def test_276():
    TestParser.checkParser("struct A { x: [i32;] }", 1)

def test_277():
    TestParser.checkParser("fn f() -> i32 i32 {}", 1)

# --- Nested / complex errors ---

def test_278():
    TestParser.checkParser("fn main() { fn inner() {} }", 1)

def test_279():
    TestParser.checkParser("fn main() { switch x { case 1: }", 1)

def test_280():
    TestParser.checkParser("fn main() { return 1;; }", 1)

def test_281():
    TestParser.checkParser("fn main() { if true { return 1; }", 1)

def test_282():
    TestParser.checkParser("fn main() { x: i32 = 5; }", 1)

def test_283():
    TestParser.checkParser("fn main() { if true {} else 5; }", 1)

def test_284():
    TestParser.checkParser("fn add(a: i32,) {}", 1)

def test_285():
    TestParser.checkParser("// comment\nfn () {}", 2)

def test_286():
    TestParser.checkParser("struct A {\n    x: i32\n    y: f32\n}", 3)

def test_287():
    TestParser.checkParser(
        "struct Point { x: i32, y: i32 }\nfn main() {\n    let p = Point { x: 1, y }\n}", 3)

def test_288():
    TestParser.checkParser(
        "fn factorial(n: i32) -> i32 {\n    if n == 0 {\n        return 1\n    }\n}", 4)

def test_289():
    TestParser.checkParser("fn main() {\n    while {}\n}", 2)

def test_290():
    TestParser.checkParser("fn main() {\n    if {}\n}", 2)

def test_291():
    TestParser.checkParser("fn main() {\n    for i in ..10 {}\n}", 2)

# --- Lexer errors caught by parser test ---

def test_292():
    TestParser.checkParser(r'fn main() { let s = "bad\q"; }', 1)

def test_293():
    TestParser.checkParser('fn main() { let s = "unclosed; }', 1)

# --- More expression errors ---

def test_294():
    TestParser.checkParser("fn main() { let x = A { field 5 }; }", 1)

def test_295():
    TestParser.checkParser("fn main() { let x = A { field: }; }", 1)

def test_296():
    TestParser.checkParser("fn main() {\n    let x = 5;\n    if {}\n}", 3)

def test_297():
    TestParser.checkParser("fn f() -> void", 1)

def test_298():
    TestParser.checkParser("fn main() { f(1; }", 1)

def test_299():
    TestParser.checkParser("fn main() { let p = A { x: 1; y: 2 }; }", 1)

def test_300():
    TestParser.checkParser("fn main() { switch x { case 1: break } }", 1)

# --- Tests for fixes applied during development ---

# varDecl: immutable var must have initializer
def test_301():
    # let x: i32; without init -> error (only `let mut` can omit init)
    TestParser.checkParser("fn main() { let x: i32; }", 1)

def test_302():
    # let x; without type and without init -> error
    TestParser.checkParser("fn main() { let x; }", 1)

def test_303():
    # let x: void; (immutable+no init) -> error (missing initializer)
    TestParser.checkParser("fn main() { let x: void; }", 1)

# switch: empty body is invalid
def test_304():
    # switch with empty braces -> error (need at least one case)
    TestParser.checkParser("fn main() { switch x {} }", 1)

# switch: default-only body is invalid
def test_305():
    # switch with only default clause -> error (need at least one case clause)
    TestParser.checkParser("fn main() { switch x { default: break; } }", 1)

# switch: default-only with statements is invalid
def test_306():
    # switch with default only (with body) -> error
    TestParser.checkParser("fn main() { switch x { default: let mut i: i32; break; } }", 1)

# program structure: struct after function is invalid
def test_307():
    # struct declaration after function declaration -> error
    TestParser.checkParser("fn main() {} struct P { x: i32 }", 1)

def test_308():
    # multiple structs mixed with functions -> error if struct comes after func
    TestParser.checkParser("fn f() {} struct A { x: i32 } struct B { y: f32 }", 1)

# struct: empty body is invalid
def test_309():
    # struct with no fields -> error
    TestParser.checkParser("struct Empty {}", 1)

# lvalue: method call form is invalid (a.foo() not allowed)
def test_310():
    # a.foo() = d should error (dot-call is not valid lvalue, error at =)
    TestParser.checkParser("fn main() { a.foo() = d; }", 1)

# switch: multiple case clauses without semicolons on missing break
def test_311():
    # switch missing semicolon on break -> error
    TestParser.checkParser("fn main() { switch x { case 1: break } }", 1)

# varDecl: immutable with type and no init -> error
def test_312():
    # let x: f32; is not valid (immutable needs init)
    TestParser.checkParser("fn main() { let x: f32; }", 1)

# varDecl: immutable array without init -> error
def test_313():
    # let a: [i32; 5]; without init -> error
    TestParser.checkParser("fn main() { let a: [i32; 5]; }", 1)

# --- varDecl fix: let mut without type AND without init is invalid ---

def test_314():
    # let mut x; has no type and no init -> parser error
    TestParser.checkParser("fn main() { let mut x; }", 1)

def test_315():
    # let mut x; multiline -> error on line 2
    TestParser.checkParser("fn main() {\n    let mut x;\n}", 2)

def test_316():
    # let mut without name -> error
    TestParser.checkParser("fn main() { let mut; }", 1)

def test_317():
    # let mut with type but no semicolon -> error
    TestParser.checkParser("fn main() { let mut x: i32 }", 1)

def test_318():
    # let mut x = ; (assign but no expr) -> error
    TestParser.checkParser("fn main() { let mut x = ; }", 1)

def test_319():
    # let mut x: i32; is VALID (mutable explicitly typed uninit)
    # (parser test only checks errors, so we test the error form instead)
    # let mut x: = 5; (colon but no type) -> error
    TestParser.checkParser("fn main() { let mut x: = 5; }", 1)

def test_320():
    # let mut x: i32 = ; (missing init expr after =) -> error
    TestParser.checkParser("fn main() { let mut x: i32 = ; }", 1)


def test_321():
    # Method call result is not a valid lvalue: a.foo() = d fails at '('
    TestParser.checkParser("fn outer() { a.foo() = d; }", 1)

def test_322():
    # ++ is not a valid operator: a++ fails at second '+'
    TestParser.checkParser("fn main() { a++; }", 1)

def test_323():
    # x<y=5: x<y is relExpr, then = is unexpected (not a valid assignment target)
    TestParser.checkParser("fn main() { x<y=5; }", 1)
