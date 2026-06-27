import sys
import os
import inspect
from antlr4 import *

sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from TestUtils import TestAST

def check_ast(input_str, expected_str):
    TestAST.checkAST(input_str, expected_str)

def test_300():
    check_ast(
        "fn main() { print_i32(1); }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([ExprStmt(CallExpr(Id(print_i32), [IntLiteral(1)]))]))])"
    )

def test_301():
    check_ast("fn main() {}", "Program([FuncDecl(Id(main), [], VoidType, Block([]))])")

def test_302():
    check_ast(
        "fn main() -> void {}",
        "Program([FuncDecl(Id(main), [], VoidType, Block([]))])"
    )

def test_303():
    check_ast(
        "fn add(a: i32, b: i32) -> i32 { return a; }",
        "Program([FuncDecl(Id(add), [VarDecl(Id(a), IntType, None, False), VarDecl(Id(b), IntType, None, False)], IntType, Block([Return(Id(a))]))])"
    )

def test_304():
    check_ast(
        "fn f() -> f32 { return 1.5; }",
        "Program([FuncDecl(Id(f), [], FloatType, Block([Return(FloatLiteral(1.5))]))])"
    )

def test_305():
    check_ast(
        "fn f() -> bool { return true; }",
        "Program([FuncDecl(Id(f), [], BoolType, Block([Return(BoolLiteral(True))]))])"
    )

def test_306():
    check_ast(
        "fn f() -> string { return \"hello\"; }",
        'Program([FuncDecl(Id(f), [], StringType, Block([Return(StringLiteral("hello"))]))])'
    )

def test_307():
    check_ast(
        "struct Point { x: i32, y: i32 }",
        "Program([StructDecl(Id(Point), [VarDecl(Id(x), IntType, None, False), VarDecl(Id(y), IntType, None, False)])])"
    )

def test_308():
    check_ast(
        "struct Pair { a: f32, b: bool }",
        "Program([StructDecl(Id(Pair), [VarDecl(Id(a), FloatType, None, False), VarDecl(Id(b), BoolType, None, False)])])"
    )

def test_309():
    check_ast(
        "fn main() { let x: i32 = 5; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), IntType, IntLiteral(5), False)]))])"
    )

def test_310():
    check_ast(
        "fn main() { let mut x: i32 = 5; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), IntType, IntLiteral(5), True)]))])"
    )

def test_311():
    check_ast(
        "fn main() { let x = 3; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, IntLiteral(3), False)]))])"
    )

def test_312():
    check_ast(
        "fn main() { let mut x: i32; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), IntType, None, True)]))])"
    )

def test_313():
    check_ast(
        "fn main() { if true { print_i32(1); } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([If(BoolLiteral(True), Block([ExprStmt(CallExpr(Id(print_i32), [IntLiteral(1)]))]), None)]))])"
    )

def test_314():
    check_ast(
        "fn main() { if false {} else {} }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([If(BoolLiteral(False), Block([]), Block([]))]))])"
    )

def test_315():
    check_ast(
        "fn main() { while true { break; } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([While(BoolLiteral(True), Block([Break()]))]))])"
    )

def test_316():
    check_ast(
        "fn main() { while true { continue; } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([While(BoolLiteral(True), Block([Continue()]))]))])"
    )

def test_317():
    check_ast(
        "fn main() { for i in 0..10 {} }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([For(Id(i), IntLiteral(0), IntLiteral(10), Block([]))]))])"
    )

def test_318():
    check_ast(
        "fn main() { return; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([Return(None)]))])"
    )

def test_319():
    check_ast(
        "fn f() -> i32 { return 42; }",
        "Program([FuncDecl(Id(f), [], IntType, Block([Return(IntLiteral(42))]))])"
    )

def test_320():
    check_ast(
        "fn main() { let x = 1 + 2; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('+', IntLiteral(1), IntLiteral(2)), False)]))])"
    )

def test_321():
    check_ast(
        "fn main() { let x = 3 - 1; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('-', IntLiteral(3), IntLiteral(1)), False)]))])"
    )

def test_322():
    check_ast(
        "fn main() { let x = 4 * 2; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('*', IntLiteral(4), IntLiteral(2)), False)]))])"
    )

def test_323():
    check_ast(
        "fn main() { let x = 8 / 4; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('/', IntLiteral(8), IntLiteral(4)), False)]))])"
    )

def test_324():
    check_ast(
        "fn main() { let x = 7 % 3; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('%', IntLiteral(7), IntLiteral(3)), False)]))])"
    )

def test_325():
    check_ast(
        "fn main() { let x = true && false; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('&&', BoolLiteral(True), BoolLiteral(False)), False)]))])"
    )

def test_326():
    check_ast(
        "fn main() { let x = true || false; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('||', BoolLiteral(True), BoolLiteral(False)), False)]))])"
    )

def test_327():
    check_ast(
        "fn main() { let x = 1 == 1; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('==', IntLiteral(1), IntLiteral(1)), False)]))])"
    )

def test_328():
    check_ast(
        "fn main() { let x = 1 != 2; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('!=', IntLiteral(1), IntLiteral(2)), False)]))])"
    )

def test_329():
    check_ast(
        "fn main() { let x = 1 < 2; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('<', IntLiteral(1), IntLiteral(2)), False)]))])"
    )

def test_330():
    check_ast(
        "fn main() { let x = 2 > 1; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('>', IntLiteral(2), IntLiteral(1)), False)]))])"
    )

def test_331():
    check_ast(
        "fn main() { let x = 1 <= 2; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('<=', IntLiteral(1), IntLiteral(2)), False)]))])"
    )

def test_332():
    check_ast(
        "fn main() { let x = 2 >= 1; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('>=', IntLiteral(2), IntLiteral(1)), False)]))])"
    )

def test_333():
    check_ast(
        "fn main() { let x = -5; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, UnaryOp('-', IntLiteral(5)), False)]))])"
    )

def test_334():
    check_ast(
        "fn main() { let x = !true; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, UnaryOp('!', BoolLiteral(True)), False)]))])"
    )

def test_335():
    check_ast(
        "fn main() { let x: [i32; 3] = [1, 2, 3]; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), ArrayType(IntType, 3), ArrayLiteral([IntLiteral(1), IntLiteral(2), IntLiteral(3)]), False)]))])"
    )

def test_336():
    check_ast(
        "fn main() { let mut a: [i32; 5]; let x = a[0]; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(a), ArrayType(IntType, 5), None, True), VarDecl(Id(x), None, ArrayCell(Id(a), IntLiteral(0)), False)]))])"
    )

def test_337():
    check_ast(
        "struct P { x: i32 } fn main() { let p = P { x: 1 }; }",
        "Program([StructDecl(Id(P), [VarDecl(Id(x), IntType, None, False)]), FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(p), None, StructInit(Id(P), [FieldInit(Id(x), IntLiteral(1))]), False)]))])"
    )

def test_338():
    check_ast(
        "struct P { x: i32 } fn main() { let p = P { x: 1 }; let v = p.x; }",
        "Program([StructDecl(Id(P), [VarDecl(Id(x), IntType, None, False)]), FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(p), None, StructInit(Id(P), [FieldInit(Id(x), IntLiteral(1))]), False), VarDecl(Id(v), None, FieldAccess(Id(p), Id(x)), False)]))])"
    )

def test_339():
    check_ast(
        "fn main() { let mut x = 0; x = 5; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, IntLiteral(0), True), ExprStmt(Assign(Id(x), IntLiteral(5)))]))])"
    )

def test_340():
    check_ast(
        "fn main() { switch 1 { case 1: break; default: } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([Switch(IntLiteral(1), [Case(IntLiteral(1), Block([Break()]))], Block([]))]))])"
    )

def test_341():
    check_ast(
        "fn main() { let x = (1 + 2) * 3; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('*', BinaryOp('+', IntLiteral(1), IntLiteral(2)), IntLiteral(3)), False)]))])"
    )

def test_342():
    check_ast(
        "fn f(x: i32) -> i32 { return x; }",
        "Program([FuncDecl(Id(f), [VarDecl(Id(x), IntType, None, False)], IntType, Block([Return(Id(x))]))])"
    )

def test_343():
    check_ast(
        "fn main() { if 1 == 1 {} else {} }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([If(BinaryOp('==', IntLiteral(1), IntLiteral(1)), Block([]), Block([]))]))])"
    )

def test_344():
    check_ast(
        "fn main() { let x = 1 + 2 + 3; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('+', BinaryOp('+', IntLiteral(1), IntLiteral(2)), IntLiteral(3)), False)]))])"
    )

def test_345():
    check_ast(
        "fn main() { let x = 2 * 3 + 4; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('+', BinaryOp('*', IntLiteral(2), IntLiteral(3)), IntLiteral(4)), False)]))])"
    )

def test_346():
    check_ast(
        "fn main() { let x = 1.0; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, FloatLiteral(1.0), False)]))])"
    )

def test_347():
    check_ast(
        "fn main() -> i32 { return 0; }",
        "Program([FuncDecl(Id(main), [], IntType, Block([Return(IntLiteral(0))]))])"
    )

def test_348():
    check_ast(
        "fn f(a: i32, b: f32) -> f32 { return b; }",
        "Program([FuncDecl(Id(f), [VarDecl(Id(a), IntType, None, False), VarDecl(Id(b), FloatType, None, False)], FloatType, Block([Return(Id(b))]))])"
    )

def test_349():
    check_ast(
        "fn main() { let x: bool = true; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), BoolType, BoolLiteral(True), False)]))])"
    )

def test_350():
    check_ast(
        "fn main() { let mut i = 0; while i < 10 { i = i + 1; } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(i), None, IntLiteral(0), True), While(BinaryOp('<', Id(i), IntLiteral(10)), Block([ExprStmt(Assign(Id(i), BinaryOp('+', Id(i), IntLiteral(1))))]))]))])"
    )

def test_351():
    check_ast(
        "fn main() { for i in 0..5 { print_i32(i); } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([For(Id(i), IntLiteral(0), IntLiteral(5), Block([ExprStmt(CallExpr(Id(print_i32), [Id(i)]))]))]))])"
    )

def test_352():
    check_ast(
        "fn main() { println_i32(1 + 2); }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([ExprStmt(CallExpr(Id(println_i32), [BinaryOp('+', IntLiteral(1), IntLiteral(2))]))]))])"
    )

def test_353():
    check_ast(
        "fn main() { let x = 1 + 2 * 3; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('+', IntLiteral(1), BinaryOp('*', IntLiteral(2), IntLiteral(3))), False)]))])"
    )

def test_354():
    check_ast(
        "struct S { a: i32, b: f32, c: bool }",
        "Program([StructDecl(Id(S), [VarDecl(Id(a), IntType, None, False), VarDecl(Id(b), FloatType, None, False), VarDecl(Id(c), BoolType, None, False)])])"
    )

def test_355():
    check_ast(
        "fn main() { if true {} else if false {} }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([If(BoolLiteral(True), Block([]), If(BoolLiteral(False), Block([]), None))]))])"
    )

def test_356():
    check_ast(
        "fn main() { if true {} else if false {} else {} }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([If(BoolLiteral(True), Block([]), If(BoolLiteral(False), Block([]), Block([])))]))])"
    )

def test_357():
    check_ast(
        "fn f() -> i32 { return 1; } fn main() { f(); }",
        "Program([FuncDecl(Id(f), [], IntType, Block([Return(IntLiteral(1))])), FuncDecl(Id(main), [], VoidType, Block([ExprStmt(CallExpr(Id(f), []))]))])"
    )

def test_358():
    check_ast(
        "fn main() { let x = -3.14; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, UnaryOp('-', FloatLiteral(3.14)), False)]))])"
    )

def test_359():
    check_ast(
        "fn main() { let x = !(1 == 2); }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, UnaryOp('!', BinaryOp('==', IntLiteral(1), IntLiteral(2))), False)]))])"
    )

def test_360():
    check_ast(
        "fn main() { let x: [f32; 2] = [1.0, 2.0]; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), ArrayType(FloatType, 2), ArrayLiteral([FloatLiteral(1.0), FloatLiteral(2.0)]), False)]))])"
    )

def test_361():
    check_ast(
        "fn main() { let mut x = 0; x = x + 1; x = x + 1; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, IntLiteral(0), True), ExprStmt(Assign(Id(x), BinaryOp('+', Id(x), IntLiteral(1)))), ExprStmt(Assign(Id(x), BinaryOp('+', Id(x), IntLiteral(1))))]))])"
    )

def test_362():
    check_ast(
        "struct P { x: i32 } fn main() { let mut p = P { x: 0 }; p.x = 5; }",
        "Program([StructDecl(Id(P), [VarDecl(Id(x), IntType, None, False)]), FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(p), None, StructInit(Id(P), [FieldInit(Id(x), IntLiteral(0))]), True), ExprStmt(Assign(FieldAccess(Id(p), Id(x)), IntLiteral(5)))]))])"
    )

def test_363():
    check_ast(
        "fn main() { let x: string = \"world\"; }",
        'Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), StringType, StringLiteral("world"), False)]))])'
    )

def test_364():
    check_ast(
        "fn main() { switch 2 { case 1: case 2: break; default: } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([Switch(IntLiteral(2), [Case(IntLiteral(1), Block([])), Case(IntLiteral(2), Block([Break()]))], Block([]))]))])"
    )

def test_365():
    check_ast(
        "fn main() { let x = true == false; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('==', BoolLiteral(True), BoolLiteral(False)), False)]))])"
    )

def test_366():
    check_ast(
        "fn f(a: bool) -> bool { return a; }",
        "Program([FuncDecl(Id(f), [VarDecl(Id(a), BoolType, None, False)], BoolType, Block([Return(Id(a))]))])"
    )

def test_367():
    check_ast(
        "fn main() { let x = 1; if true { let x = 2; } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, IntLiteral(1), False), If(BoolLiteral(True), Block([VarDecl(Id(x), None, IntLiteral(2), False)]), None)]))])"
    )

def test_368():
    check_ast(
        "fn f() -> i32 { let x = 1; let y = 2; return x + y; }",
        "Program([FuncDecl(Id(f), [], IntType, Block([VarDecl(Id(x), None, IntLiteral(1), False), VarDecl(Id(y), None, IntLiteral(2), False), Return(BinaryOp('+', Id(x), Id(y)))]))])"
    )

def test_369():
    check_ast(
        "fn main() { let x = 1 + 2 - 3; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('-', BinaryOp('+', IntLiteral(1), IntLiteral(2)), IntLiteral(3)), False)]))])"
    )

def test_370():
    check_ast(
        "fn f(x: i32, y: i32) -> i32 { return x + y; }",
        "Program([FuncDecl(Id(f), [VarDecl(Id(x), IntType, None, False), VarDecl(Id(y), IntType, None, False)], IntType, Block([Return(BinaryOp('+', Id(x), Id(y)))]))])"
    )

def test_371():
    check_ast(
        "fn main() { print_bool(true); }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([ExprStmt(CallExpr(Id(print_bool), [BoolLiteral(True)]))]))])"
    )

def test_372():
    check_ast(
        "fn main() { println(); }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([ExprStmt(CallExpr(Id(println), []))]))])"
    )

def test_373():
    check_ast(
        "fn main() { let x = 10 / 2 * 3; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('*', BinaryOp('/', IntLiteral(10), IntLiteral(2)), IntLiteral(3)), False)]))])"
    )

def test_374():
    check_ast(
        "fn main() { let mut a: [i32; 3]; a[0] = 1; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(a), ArrayType(IntType, 3), None, True), ExprStmt(Assign(ArrayCell(Id(a), IntLiteral(0)), IntLiteral(1)))]))])"
    )

def test_375():
    check_ast(
        "fn main() { let x = 1; let y = x; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, IntLiteral(1), False), VarDecl(Id(y), None, Id(x), False)]))])"
    )

def test_376():
    check_ast(
        "fn main() { switch true { case true: print_i32(1); default: } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([Switch(BoolLiteral(True), [Case(BoolLiteral(True), Block([ExprStmt(CallExpr(Id(print_i32), [IntLiteral(1)]))]))], Block([]))]))])"
    )

def test_377():
    check_ast(
        "fn fib(n: i32) -> i32 { if n < 2 { return n; } return fib(n - 1) + fib(n - 2); }",
        "Program([FuncDecl(Id(fib), [VarDecl(Id(n), IntType, None, False)], IntType, Block([If(BinaryOp('<', Id(n), IntLiteral(2)), Block([Return(Id(n))]), None), Return(BinaryOp('+', CallExpr(Id(fib), [BinaryOp('-', Id(n), IntLiteral(1))]), CallExpr(Id(fib), [BinaryOp('-', Id(n), IntLiteral(2))])))]))])"
    )

def test_378():
    check_ast(
        "fn main() { let x: f32 = 3.14; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), FloatType, FloatLiteral(3.14), False)]))])"
    )

def test_379():
    check_ast(
        "fn main() { let x = 1 + 2; let y = x * 3; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('+', IntLiteral(1), IntLiteral(2)), False), VarDecl(Id(y), None, BinaryOp('*', Id(x), IntLiteral(3)), False)]))])"
    )

def test_380():
    check_ast(
        "fn main() { let x = true && true || false; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('||', BinaryOp('&&', BoolLiteral(True), BoolLiteral(True)), BoolLiteral(False)), False)]))])"
    )

def test_381():
    check_ast(
        "struct Node { val: i32, idx: i32 }",
        "Program([StructDecl(Id(Node), [VarDecl(Id(val), IntType, None, False), VarDecl(Id(idx), IntType, None, False)])])"
    )

def test_382():
    check_ast(
        "fn main() { let mut x = 0; x = x + 1; print_i32(x); }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, IntLiteral(0), True), ExprStmt(Assign(Id(x), BinaryOp('+', Id(x), IntLiteral(1)))), ExprStmt(CallExpr(Id(print_i32), [Id(x)]))]))])"
    )

def test_383():
    check_ast(
        "fn square(n: i32) -> i32 { return n * n; }",
        "Program([FuncDecl(Id(square), [VarDecl(Id(n), IntType, None, False)], IntType, Block([Return(BinaryOp('*', Id(n), Id(n)))]))])"
    )

def test_384():
    check_ast(
        "fn main() { let x: [bool; 2] = [true, false]; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), ArrayType(BoolType, 2), ArrayLiteral([BoolLiteral(True), BoolLiteral(False)]), False)]))])"
    )

def test_385():
    check_ast(
        "fn max(a: i32, b: i32) -> i32 { if a > b { return a; } return b; }",
        "Program([FuncDecl(Id(max), [VarDecl(Id(a), IntType, None, False), VarDecl(Id(b), IntType, None, False)], IntType, Block([If(BinaryOp('>', Id(a), Id(b)), Block([Return(Id(a))]), None), Return(Id(b))]))])"
    )

def test_386():
    check_ast(
        "fn main() { let x = 1; let y = 2; let z = x + y; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, IntLiteral(1), False), VarDecl(Id(y), None, IntLiteral(2), False), VarDecl(Id(z), None, BinaryOp('+', Id(x), Id(y)), False)]))])"
    )

def test_387():
    check_ast(
        "fn main() { for i in 0..3 { for j in 0..3 {} } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([For(Id(i), IntLiteral(0), IntLiteral(3), Block([For(Id(j), IntLiteral(0), IntLiteral(3), Block([]))]))]))])"
    )

def test_388():
    check_ast(
        "fn g(x: i32) -> i32 { return x * 2; } fn main() { let v = g(3); }",
        "Program([FuncDecl(Id(g), [VarDecl(Id(x), IntType, None, False)], IntType, Block([Return(BinaryOp('*', Id(x), IntLiteral(2)))])), FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(v), None, CallExpr(Id(g), [IntLiteral(3)]), False)]))])"
    )

def test_389():
    check_ast(
        "fn main() { let x: i32 = 0; let mut y: i32 = x; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), IntType, IntLiteral(0), False), VarDecl(Id(y), IntType, Id(x), True)]))])"
    )

def test_390():
    check_ast(
        "fn main() { let x = 1 != 2; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('!=', IntLiteral(1), IntLiteral(2)), False)]))])"
    )

def test_391():
    check_ast(
        "fn main() { let x = 4 / 2 + 1; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('+', BinaryOp('/', IntLiteral(4), IntLiteral(2)), IntLiteral(1)), False)]))])"
    )

def test_392():
    check_ast(
        "struct Empty { x: i32 }",
        "Program([StructDecl(Id(Empty), [VarDecl(Id(x), IntType, None, False)])])"
    )

def test_393():
    check_ast(
        "fn main() { print_string(\"hi\"); }",
        'Program([FuncDecl(Id(main), [], VoidType, Block([ExprStmt(CallExpr(Id(print_string), [StringLiteral("hi")]))]))])'
    )

def test_394():
    check_ast(
        "fn main() { let x = 10 % 3; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('%', IntLiteral(10), IntLiteral(3)), False)]))])"
    )

def test_395():
    check_ast(
        "fn main() { let x = 1 + 2; let y = x == 3; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('+', IntLiteral(1), IntLiteral(2)), False), VarDecl(Id(y), None, BinaryOp('==', Id(x), IntLiteral(3)), False)]))])"
    )

def test_396():
    check_ast(
        "fn main() { let mut x: i32 = 0; x = 1; x = 2; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), IntType, IntLiteral(0), True), ExprStmt(Assign(Id(x), IntLiteral(1))), ExprStmt(Assign(Id(x), IntLiteral(2)))]))])"
    )

def test_397():
    check_ast(
        "fn main() { let x = 2 * 3 * 4; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('*', BinaryOp('*', IntLiteral(2), IntLiteral(3)), IntLiteral(4)), False)]))])"
    )

def test_398():
    check_ast(
        "fn main() { let x = 1 >= 1; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('>=', IntLiteral(1), IntLiteral(1)), False)]))])"
    )

def test_399():
    check_ast(
        "fn main() { let x = 0 <= 0; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), None, BinaryOp('<=', IntLiteral(0), IntLiteral(0)), False)]))])"
    )

# --- Tests for fixes applied during development ---

def test_400():
    # mutable var without initializer: let mut x: i32; -> VarDecl with is_mut=True, init=None
    check_ast(
        "fn main() { let mut x: i32; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), IntType, None, True)]))])"
    )

def test_401():
    # mutable array var without initializer
    check_ast(
        "fn main() { let mut a: [i32; 5]; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(a), ArrayType(IntType, 5), None, True)]))])"
    )

def test_402():
    # switch with case-only (no default) -> default becomes Block([])
    check_ast(
        "fn main() { switch x { case 1: break; } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([Switch(Id(x), [Case(IntLiteral(1), Block([Break()]))], Block([]))]))])"
    )

def test_403():
    # switch with default BEFORE case clauses (valid ordering)
    check_ast(
        "fn main() { switch x { default: break; case 1: break; } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([Switch(Id(x), [Case(IntLiteral(1), Block([Break()]))], Block([Break()]))]))])"
    )

def test_404():
    # switch with multiple cases and default at end
    check_ast(
        "fn main() { switch x { case 1: break; case 2: break; default: break; } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([Switch(Id(x), [Case(IntLiteral(1), Block([Break()])), Case(IntLiteral(2), Block([Break()]))], Block([Break()]))]))])"
    )

def test_405():
    # nested blocks: fn main(){{{{}}}} -> Block inside Block inside Block
    check_ast(
        "fn main(){{{{}}}}",
        "Program([FuncDecl(Id(main), [], VoidType, Block([Block([Block([Block([])])])]))])"
    )

def test_406():
    # program: struct declarations before function declarations
    check_ast(
        "struct A { x: i32 } fn main() {}",
        "Program([StructDecl(Id(A), [VarDecl(Id(x), IntType, None, False)]), FuncDecl(Id(main), [], VoidType, Block([]))])"
    )

def test_407():
    # mixed mutable/immutable vars in one block
    check_ast(
        "fn main() { let x: i32 = 0; let mut y: f32; }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([VarDecl(Id(x), IntType, IntLiteral(0), False), VarDecl(Id(y), FloatType, None, True)]))])"
    )

def test_408():
    # mutable var in function with return type
    check_ast(
        "fn f() -> i32 { let mut x: i32; return 0; }",
        "Program([FuncDecl(Id(f), [], IntType, Block([VarDecl(Id(x), IntType, None, True), Return(IntLiteral(0))]))])"
    )

def test_409():
    # block as statement inside if branch
    check_ast(
        "fn main() { if true { {} } }",
        "Program([FuncDecl(Id(main), [], VoidType, Block([If(BoolLiteral(True), Block([Block([])]), None)]))])"
    )

def test_410():
    # program with only struct declarations (no functions) is syntactically valid
    check_ast(
        "struct Point { x: i32, y: i32 }",
        "Program([StructDecl(Id(Point), [VarDecl(Id(x), IntType, None, False), VarDecl(Id(y), IntType, None, False)])])"
    )
