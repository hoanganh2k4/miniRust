import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

import pytest
from checker.StaticChecker import StaticChecker
from checker.StaticError import *
from TestUtils import TestChecker
from utils.AST import *


def test_401():
    source = "fn main() {pprint(1);}"
    TestChecker.checkChecker(source, "UndeclaredFunction(pprint)")


def test_402():
    ast_obj = Program([FuncDecl(Id("main"), [], VoidType, Block([ExprStmt(CallExpr(Id("pprint"), [IntLiteral(1)]))]))])
    TestChecker.checkChecker(ast_obj, "UndeclaredFunction(pprint)")


def test_403():
    source = "fn main() { print_i32(1); }"
    TestChecker.checkChecker(source, "Success")


def test_404():
    source = "fn main() { println_i32(42); }"
    TestChecker.checkChecker(source, "Success")


def test_405():
    source = "fn main() { print_f32(1.0); }"
    TestChecker.checkChecker(source, "Success")


def test_406():
    source = "fn main() { let x: i32 = 5; print_i32(x); }"
    TestChecker.checkChecker(source, "Success")


def test_407():
    source = "fn main() { let x: i32 = 5; let x: i32 = 6; }"
    TestChecker.checkChecker(source, "Redeclared(Variable, x)")


def test_408():
    source = "fn f() {} fn f() {}"
    TestChecker.checkChecker(source, "Redeclared(Function, f)")


def test_409():
    source = "struct A { x: i32 } struct A { y: i32 }"
    TestChecker.checkChecker(source, "Redeclared(Struct, A)")


def test_410():
    source = "struct A { x: i32, x: f32 }"
    TestChecker.checkChecker(source, "Redeclared(Member, x)")


def test_411():
    source = "fn f(a: i32, a: i32) {}"
    TestChecker.checkChecker(source, "Redeclared(Parameter, a)")


def test_412():
    source = "fn f(x: i32) { let x = 1; }"
    TestChecker.checkChecker(source, "Redeclared(Variable, x)")


def test_413():
    source = "fn main() { print_i32(x); }"
    TestChecker.checkChecker(source, "UndeclaredIdentifier(x)")


def test_414():
    source = "fn main() { unknown_func(); }"
    TestChecker.checkChecker(source, "UndeclaredFunction(unknown_func)")


def test_415():
    source = "fn main() { let p = A { x: 1 }; }"
    TestChecker.checkChecker(source, "UndeclaredStruct(A)")


def test_416():
    source = "fn main() { let x: i32 = true; }"
    TestChecker.checkChecker(source, "TypeMismatchInStatement(VarDecl(Id(x), IntType, BoolLiteral(True), False))")


def test_417():
    source = "fn main() { if 1 {} }"
    TestChecker.checkChecker(source, "TypeMismatchInStatement(If(IntLiteral(1), Block([]), None))")


def test_418():
    source = "fn main() { while 1 {} }"
    TestChecker.checkChecker(source, "TypeMismatchInStatement(While(IntLiteral(1), Block([])))")


def test_419():
    source = "fn main() { break; }"
    TestChecker.checkChecker(source, "MustInLoop(Break())")


def test_420():
    source = "fn main() { continue; }"
    TestChecker.checkChecker(source, "MustInLoop(Continue())")


def test_421():
    source = "fn f() -> i32 { return; }"
    TestChecker.checkChecker(source, "TypeMismatchInStatement(Return(None))")


def test_422():
    source = "fn main() { return 1; }"
    TestChecker.checkChecker(source, "TypeMismatchInStatement(Return(IntLiteral(1)))")


def test_423():
    source = "fn main() { let x: i32 = 1; x = 2; }"
    TestChecker.checkChecker(source, "CannotAssignToConstant(Assign(Id(x), IntLiteral(2)))")


def test_424():
    source = "fn main() { let mut x: i32 = 1; x = 2; }"
    TestChecker.checkChecker(source, "Success")


def test_425():
    source = "fn main() { let x = 1 + true; }"
    TestChecker.checkChecker(source, "TypeMismatchInExpression(BinaryOp('+', IntLiteral(1), BoolLiteral(True)))")


def test_426():
    source = "fn main() { let x = true + false; }"
    TestChecker.checkChecker(source, "TypeMismatchInExpression(BinaryOp('+', BoolLiteral(True), BoolLiteral(False)))")


def test_427():
    source = "fn main() { let x = -true; }"
    TestChecker.checkChecker(source, "TypeMismatchInExpression(UnaryOp('-', BoolLiteral(True)))")


def test_428():
    source = "fn main() { let x = !1; }"
    TestChecker.checkChecker(source, "TypeMismatchInExpression(UnaryOp('!', IntLiteral(1)))")


def test_429():
    source = "fn main() { let x: i32 = 1 + 2; }"
    TestChecker.checkChecker(source, "Success")


def test_430():
    source = "fn main() { let x: f32 = 1.0 + 2.0; }"
    TestChecker.checkChecker(source, "Success")


def test_431():
    source = "fn main() { let x: f32 = 1 + 2.0; }"
    TestChecker.checkChecker(source, "Success")


def test_432():
    source = "fn main() { let x: f32 = 2.0 + 1; }"
    TestChecker.checkChecker(source, "Success")


def test_433():
    source = "fn main() { while true { break; } }"
    TestChecker.checkChecker(source, "Success")


def test_434():
    source = "fn main() { while true { continue; } }"
    TestChecker.checkChecker(source, "Success")


def test_435():
    source = "fn main() { for i in 0..10 { break; } }"
    TestChecker.checkChecker(source, "Success")


def test_436():
    source = "fn main() { for i in 0..10 { continue; } }"
    TestChecker.checkChecker(source, "Success")


def test_437():
    source = "fn f() -> i32 { return 1; } fn main() { let x = f(); }"
    TestChecker.checkChecker(source, "Success")


def test_438():
    source = "fn f(x: i32) -> i32 { return x; } fn main() { f(1); }"
    TestChecker.checkChecker(source, "Success")


def test_439():
    source = "fn f(x: i32) {} fn main() { f(true); }"
    TestChecker.checkChecker(source, "TypeMismatchInExpression(CallExpr(Id(f), [BoolLiteral(True)]))")


def test_440():
    source = "fn f(x: i32) {} fn main() { f(1, 2); }"
    TestChecker.checkChecker(source, "TypeMismatchInExpression(CallExpr(Id(f), [IntLiteral(1), IntLiteral(2)]))")


def test_441():
    source = "struct P { x: i32 } fn main() { let p = P { x: 1 }; }"
    TestChecker.checkChecker(source, "Success")


def test_442():
    source = "struct P { x: i32 } fn main() { let p = P { x: true }; }"
    TestChecker.checkChecker(source, "TypeMismatchInExpression(StructInit(Id(P), [FieldInit(Id(x), BoolLiteral(True))]))")


def test_443():
    source = "struct P { x: i32 } fn main() { let p = P { x: 1 }; let v = p.x; }"
    TestChecker.checkChecker(source, "Success")


def test_444():
    source = "struct P { x: i32 } fn main() { let p = P { x: 1 }; let v = p.z; }"
    TestChecker.checkChecker(source, "TypeMismatchInExpression(FieldAccess(Id(p), Id(z)))")


def test_445():
    source = "fn main() { let a: [i32; 3] = [1, 2, 3]; let x = a[0]; }"
    TestChecker.checkChecker(source, "Success")


def test_446():
    source = "fn main() { let a: [i32; 3] = [1, 2, 3]; let x = a[true]; }"
    TestChecker.checkChecker(source, "TypeMismatchInExpression(ArrayCell(Id(a), BoolLiteral(True)))")


def test_447():
    source = "fn main() { let mut x: i32; }"
    TestChecker.checkChecker(source, "Success")


def test_448():
    source = "fn main() { let x = 1; let y = x + 2; }"
    TestChecker.checkChecker(source, "Success")


def test_449():
    source = "fn main() { let x = 1 < 2; }"
    TestChecker.checkChecker(source, "Success")


def test_450():
    source = "fn main() { let x = 1 > 2; }"
    TestChecker.checkChecker(source, "Success")


def test_451():
    source = "fn main() { let x = true && false; }"
    TestChecker.checkChecker(source, "Success")


def test_452():
    source = "fn main() { let x = true || false; }"
    TestChecker.checkChecker(source, "Success")


def test_453():
    source = "fn main() { let x = 1 == 2; }"
    TestChecker.checkChecker(source, "Success")


def test_454():
    source = "fn main() { let x = 1 != 2; }"
    TestChecker.checkChecker(source, "Success")


def test_455():
    source = "fn main() { let x = 1 >= 1; }"
    TestChecker.checkChecker(source, "Success")


def test_456():
    source = "fn main() { let x = 1 <= 1; }"
    TestChecker.checkChecker(source, "Success")


def test_457():
    source = "fn main() { let x = 7 % 3; }"
    TestChecker.checkChecker(source, "Success")


def test_458():
    source = "fn main() { let x = 1.0 % 2.0; }"
    TestChecker.checkChecker(source, "TypeMismatchInExpression(BinaryOp('%', FloatLiteral(1.0), FloatLiteral(2.0)))")


def test_459():
    source = "fn main() { let x = 1; let y = 2; let z = x + y; }"
    TestChecker.checkChecker(source, "Success")


def test_460():
    source = "fn main() { let x = 1; { let y = x; } }"
    TestChecker.checkChecker(source, "Success")


def test_461():
    source = "fn main() { let x = 1; if true { let x = 2; } }"
    TestChecker.checkChecker(source, "Success")


def test_462():
    source = "fn f(x: i32) { let y = x + 1; }"
    TestChecker.checkChecker(source, "Success")


def test_463():
    source = "fn main() { switch 1 { case 1: print_i32(1); default: } }"
    TestChecker.checkChecker(source, "Success")


def test_464():
    source = "fn main() { switch true { case true: print_i32(1); default: } }"
    TestChecker.checkChecker(source, "Success")


def test_465():
    source = "fn main() { switch 1.0 { case 1: break; } }"
    TestChecker.checkChecker(source, "TypeMismatchInStatement(Switch(FloatLiteral(1.0), [Case(IntLiteral(1), Block([Break()]))], Block([])))")


def test_466():
    source = "fn f() -> i32 { return 1; } fn g() -> i32 { return f(); }"
    TestChecker.checkChecker(source, "Success")


def test_467():
    source = "fn main() { print_i32(1 + 2); }"
    TestChecker.checkChecker(source, "Success")


def test_468():
    source = "fn main() { print_f32(1.5); }"
    TestChecker.checkChecker(source, "Success")


def test_469():
    source = "fn main() { print_bool(true); }"
    TestChecker.checkChecker(source, "Success")


def test_470():
    source = "fn main() { print_string(\"hello\"); }"
    TestChecker.checkChecker(source, "Success")


def test_471():
    source = "fn main() { println(); }"
    TestChecker.checkChecker(source, "Success")


def test_472():
    source = "fn main() { let x: bool = 1 < 2; }"
    TestChecker.checkChecker(source, "Success")


def test_473():
    source = "fn main() { let x: bool = 1 + 2; }"
    TestChecker.checkChecker(source, "TypeMismatchInStatement(VarDecl(Id(x), BoolType, BinaryOp('+', IntLiteral(1), IntLiteral(2)), False))")


def test_474():
    source = "fn main() { let mut x: i32 = 0; x = x + 1; }"
    TestChecker.checkChecker(source, "Success")


def test_475():
    source = "fn main() { let x: i32 = 0; x = x + 1; }"
    TestChecker.checkChecker(source, "CannotAssignToConstant(Assign(Id(x), BinaryOp('+', Id(x), IntLiteral(1))))")


def test_476():
    source = "fn f(x: i32) { x = 1; }"
    TestChecker.checkChecker(source, "CannotAssignToConstant(Assign(Id(x), IntLiteral(1)))")


def test_477():
    source = "fn fib(n: i32) -> i32 { if n < 2 { return n; } return fib(n-1)+fib(n-2); }"
    TestChecker.checkChecker(source, "Success")


def test_478():
    source = "fn main() { for i in 0..5 { print_i32(i); } }"
    TestChecker.checkChecker(source, "Success")


def test_479():
    source = "fn main() { for i in 0..5 { let x = i + 1; } }"
    TestChecker.checkChecker(source, "Success")


def test_480():
    source = "fn main() { let a: [i32; 3] = [1, 2, 3]; let x = a[1]; }"
    TestChecker.checkChecker(source, "Success")


def test_481():
    source = "struct P { x: i32, y: f32 } fn main() { let p = P { x: 1, y: 2.0 }; }"
    TestChecker.checkChecker(source, "Success")


def test_482():
    source = "struct P { x: i32 } fn main() { let mut p = P { x: 1 }; p.x = 2; }"
    TestChecker.checkChecker(source, "Success")


def test_483():
    source = "struct P { x: i32 } fn main() { let p = P { x: 1 }; p.x = 2; }"
    TestChecker.checkChecker(source, "CannotAssignToConstant(Assign(FieldAccess(Id(p), Id(x)), IntLiteral(2)))")


def test_484():
    source = "fn main() { let x = 1; let y = 1.0; let z = x + y; }"
    TestChecker.checkChecker(source, "Success")


def test_485():
    source = "fn main() { let x = -5; }"
    TestChecker.checkChecker(source, "Success")


def test_486():
    source = "fn main() { let x = !false; }"
    TestChecker.checkChecker(source, "Success")


def test_487():
    source = "fn main() { let x: i32 = 0; if true { let x: i32 = 1; } }"
    TestChecker.checkChecker(source, "Success")


def test_488():
    source = "fn f() -> f32 { return 1; }"
    TestChecker.checkChecker(source, "Success")


def test_489():
    source = "fn f() -> i32 { return 1.0; }"
    TestChecker.checkChecker(source, "TypeMismatchInStatement(Return(FloatLiteral(1.0)))")


def test_490():
    source = "fn main() { print_i32(1); print_i32(2); print_i32(3); }"
    TestChecker.checkChecker(source, "Success")


def test_491():
    source = "fn main() { let x = 2 * 3 + 1; }"
    TestChecker.checkChecker(source, "Success")


def test_492():
    source = "fn main() { let mut x = 0; while x < 5 { x = x + 1; } }"
    TestChecker.checkChecker(source, "Success")


def test_493():
    source = "fn f(a: i32, b: i32) -> i32 { return a + b; } fn main() { let r = f(1, 2); }"
    TestChecker.checkChecker(source, "Success")


def test_494():
    source = "fn main() { let x: f32 = 1.0; print_f32(x); }"
    TestChecker.checkChecker(source, "Success")


def test_495():
    source = "fn main() { print_i32(1 == 1); }"
    TestChecker.checkChecker(source, "TypeMismatchInExpression(CallExpr(Id(print_i32), [BinaryOp('==', IntLiteral(1), IntLiteral(1))]))")


def test_496():
    source = "fn main() { let x = 1; let y: bool = x == 1; }"
    TestChecker.checkChecker(source, "Success")


def test_497():
    source = "fn main() { let x = true; let y = x && true; }"
    TestChecker.checkChecker(source, "Success")


def test_498():
    source = "fn main() { let x = 1; let y = 2; let z = x * y + 1; }"
    TestChecker.checkChecker(source, "Success")


def test_499():
    source = "fn main() { let x = 0 <= 0; }"
    TestChecker.checkChecker(source, "Success")


def test_500():
    source = "fn main() { let x = 1; let y = -x; }"
    TestChecker.checkChecker(source, "Success")


# --- Tests for fixes applied during development ---

def test_501():
    # mutable var without init: checker accepts it (no error)
    source = "fn main() { let mut x: i32; }"
    TestChecker.checkChecker(source, "Success")

def test_502():
    # mutable var without init, then assigned: checker accepts
    source = "fn main() { let mut x: i32; x = 5; }"
    TestChecker.checkChecker(source, "Success")

def test_503():
    # void type in var decl: parser accepts, checker also accepts (semantic type check deferred)
    source = "fn main() { let mut x: void; }"
    TestChecker.checkChecker(source, "Success")

def test_504():
    # switch on i32 expr with int case literals: valid (use return to avoid MustInLoop)
    source = "fn main() { let x: i32 = 1; switch x { case 1: return; } }"
    TestChecker.checkChecker(source, "Success")

def test_505():
    # switch: default before case is valid in parser and checker
    source = "fn main() { let x: i32 = 0; switch x { default: return; case 0: return; } }"
    TestChecker.checkChecker(source, "Success")

def test_506():
    # nested blocks are valid
    source = "fn main() { { { let x: i32 = 1; } } }"
    TestChecker.checkChecker(source, "Success")

def test_507():
    # mutable array without init: checker accepts
    source = "fn main() { let mut a: [i32; 3]; }"
    TestChecker.checkChecker(source, "Success")

def test_508():
    # program with only struct declarations: checker may or may not require main
    source = "struct Point { x: i32, y: i32 }"
    TestChecker.checkChecker(source, "Success")

def test_509():
    # immutable var with init: valid
    source = "fn main() { let x: i32 = 42; }"
    TestChecker.checkChecker(source, "Success")

def test_510():
    # struct declaration before function: valid program structure
    source = "struct A { x: i32 } fn main() { let a: A = A { x: 1 }; }"
    TestChecker.checkChecker(source, "Success")
