import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from utils.AST import *
from TestUtils import CodeGenerator

cg = CodeGenerator()

def r(code): return cg.generate_and_run(code)

def test_001():
    assert r("fn main() { print_i32(1); }") == "1"

def test_002():
    assert r("fn main() { println_i32(42); }") == "42\n"

def test_003():
    assert r("fn main() { print_i32(0); }") == "0"

def test_004():
    assert r("fn main() { print_i32(-1); }") == "-1"

def test_005():
    assert r("fn main() { print_i32(100); }") == "100"

def test_006():
    assert r("fn main() { print_i32(1); print_i32(2); }") == "12"

def test_007():
    assert r("fn main() { println_i32(1); println_i32(2); }") == "1\n2\n"

def test_008():
    assert r("fn main() { let x: i32 = 5; print_i32(x); }") == "5"

def test_009():
    assert r("fn main() { let x = 3; let y = 4; print_i32(x + y); }") == "7"

def test_010():
    assert r("fn main() { let x = 10; let y = 3; print_i32(x - y); }") == "7"

def test_011():
    assert r("fn main() { switch 1 { case 1: print_i32(1); default: print_i32(0); } }") == "1"

def test_012():
    assert r("fn main() { switch 2 { case 1: print_i32(1); default: print_i32(0); } }") == "0"

def test_013():
    assert r("fn main() { switch 2 { case 1: print_i32(1); case 2: print_i32(2); default: } }") == "2"

def test_014():
    assert r("fn main() { switch 3 { case 1: print_i32(1); case 2: print_i32(2); default: print_i32(3); } }") == "3"

def test_015():
    assert r("fn main() { let mut x = 0; switch x { case 0: x = 1; default: } print_i32(x); }") == "1"

def test_016():
    assert r("fn main() { let mut i = 0; while i < 3 { print_i32(i); i = i + 1; } }") == "012"

def test_017():
    assert r("fn main() { let mut i = 0; while i < 5 { i = i + 1; } print_i32(i); }") == "5"

def test_018():
    assert r("fn main() { for i in 0..3 { print_i32(i); } }") == "012"

def test_019():
    assert r("fn main() { for i in 0..5 { print_i32(i); } }") == "01234"

def test_020():
    assert r("fn main() { for i in 1..4 { print_i32(i); } }") == "123"

def test_021():
    assert r("fn main() { let mut s = 0; for i in 0..5 { s = s + i; } print_i32(s); }") == "10"

def test_022():
    assert r("fn main() { for i in 0..3 { for j in 0..3 { print_i32(1); } } }") == "111111111"

def test_023():
    assert r("fn main() { let mut i = 0; while i < 0 { print_i32(i); i = i + 1; } print_i32(9); }") == "9"

def test_024():
    assert r("fn main() { let mut x = 1; while x < 100 { x = x * 2; } print_i32(x); }") == "128"

def test_025():
    assert r("fn main() { for i in 0..4 { println_i32(i); } }") == "0\n1\n2\n3\n"

def test_026():
    assert r("fn main() { let mut i = 0; while i < 10 { if i == 3 { break; } i = i + 1; } print_i32(i); }") == "3"

def test_027():
    assert r("fn main() { let mut s = 0; let mut i = 0; while i < 10 { i = i + 1; if i == 5 { continue; } s = s + i; } print_i32(s); }") == "50"

def test_028():
    assert r("fn main() { for i in 0..10 { if i == 5 { break; } print_i32(i); } }") == "01234"

def test_029():
    assert r("fn main() { let mut s = 0; for i in 0..10 { if i == 2 { continue; } s = s + i; } print_i32(s); }") == "43"

def test_030():
    assert r("fn main() { let mut i = 0; while true { if i >= 3 { break; } print_i32(i); i = i + 1; } }") == "012"

def test_031():
    assert r("fn main() { for i in 0..5 { if i == 3 { break; } println_i32(i); } }") == "0\n1\n2\n"

def test_032():
    assert r("fn main() { let mut x = 0; while x < 5 { x = x + 1; if x == 3 { continue; } print_i32(x); } }") == "1245"

def test_033():
    assert r("fn main() { for i in 0..3 { for j in 0..3 { if j == 1 { break; } print_i32(j); } } }") == "000"

def test_034():
    assert r("fn main() { let mut i = 0; while i < 5 { i = i + 1; if i % 2 == 0 { continue; } print_i32(i); } }") == "135"

def test_035():
    assert r("fn main() { let mut s = 0; for i in 1..6 { s = s + i; } print_i32(s); }") == "15"

def test_036():
    assert r("fn main() { let mut p = 1; for i in 1..5 { p = p * i; } print_i32(p); }") == "24"

def test_037():
    assert r("fn main() { for i in 0..3 { let x = i * 2; print_i32(x); } }") == "024"

def test_038():
    assert r("fn main() { let mut x = 10; while x > 0 { x = x - 3; } print_i32(x); }") == "-2"

def test_039():
    assert r("fn main() { let mut cnt = 0; for i in 0..10 { if i % 2 == 0 { cnt = cnt + 1; } } print_i32(cnt); }") == "5"

def test_040():
    assert r("fn main() { let mut s = 0; let mut i = 1; while i <= 10 { s = s + i; i = i + 1; } print_i32(s); }") == "55"

def test_041():
    assert r("fn main() { let x = 1; switch x { case 1: print_i32(10); case 2: print_i32(20); default: print_i32(30); } }") == "10"

def test_042():
    assert r("fn main() { let x = 2; switch x { case 1: print_i32(10); case 2: print_i32(20); default: print_i32(30); } }") == "20"

def test_043():
    assert r("fn main() { let x = 3; switch x { case 1: print_i32(10); case 2: print_i32(20); default: print_i32(30); } }") == "30"

def test_044():
    assert r("fn main() { switch 0 { case 0: print_i32(0); default: } }") == "0"

def test_045():
    assert r("fn main() { switch 5 { case 1: case 2: default: print_i32(99); } }") == "99"

def test_046():
    assert r("struct P { x: i32 } fn main() { let p = P { x: 42 }; print_i32(p.x); }") == "42"

def test_047():
    assert r("struct P { x: i32, y: i32 } fn main() { let p = P { x: 3, y: 4 }; print_i32(p.x + p.y); }") == "7"

def test_048():
    assert r("struct P { x: i32 } fn main() { let mut p = P { x: 1 }; p.x = 10; print_i32(p.x); }") == "10"

def test_049():
    assert r("struct P { x: i32, y: i32 } fn main() { let p = P { x: 5, y: 3 }; print_i32(p.x - p.y); }") == "2"

def test_050():
    assert r("struct C { val: i32 } fn main() { let c = C { val: 0 }; print_i32(c.val); }") == "0"

def test_051():
    assert r("struct R { w: i32, h: i32 } fn main() { let r = R { w: 3, h: 4 }; print_i32(r.w * r.h); }") == "12"

def test_052():
    assert r("struct S { a: i32 } fn main() { let mut s = S { a: 5 }; s.a = s.a * 2; print_i32(s.a); }") == "10"

def test_053():
    assert r("fn main() { let x = true && true; print_bool(x); }") == "true"

def test_054():
    assert r("fn main() { let x = true && false; print_bool(x); }") == "false"

def test_055():
    assert r("fn main() { let x = false || true; print_bool(x); }") == "true"

def test_056():
    assert r("fn main() { let x = false || false; print_bool(x); }") == "false"

def test_057():
    assert r("fn main() { let x = true && false || true; print_bool(x); }") == "true"

def test_058():
    assert r("fn main() { let mut i = 0; while i < 5 { i = i + 1; if i == 3 { break; } } print_i32(i); }") == "3"

def test_059():
    assert r("fn main() { let mut s = 0; for i in 0..5 { if i % 2 == 1 { continue; } s = s + i; } print_i32(s); }") == "6"

def test_060():
    assert r("fn main() { for i in 0..10 { if i > 3 { break; } } print_i32(1); }") == "1"

def test_061():
    assert r("fn main() { let mut x = 0; while x < 10 { x = x + 1; if x == 7 { break; } } print_i32(x); }") == "7"

def test_062():
    assert r("fn main() { let mut cnt = 0; for i in 0..20 { if i % 3 == 0 { continue; } cnt = cnt + 1; } print_i32(cnt); }") == "13"

def test_063():
    assert r("fn main() { let mut i = 0; while i < 100 { i = i + 1; if i * i > 50 { break; } } print_i32(i); }") == "8"

def test_064():
    assert r("fn main() { let mut s = 0; let mut i = 0; while i < 10 { i = i + 1; if i == 3 || i == 7 { continue; } s = s + 1; } print_i32(s); }") == "8"

def test_065():
    assert r("fn main() { let mut x = 0; for i in 0..5 { x = x + 1; if x == 3 { break; } } print_i32(x); }") == "3"

def test_066():
    assert r("fn main() { for i in 0..3 { if i == 1 { continue; } print_i32(i); } }") == "02"

def test_067():
    assert r("fn main() { let mut s = 0; while s < 10 { s = s + 3; if s > 8 { break; } } print_i32(s); }") == "9"

def test_068():
    assert r("fn main() { let mut x = 0; let mut y = 0; x = y = 5; print_i32(x); print_i32(y); }") == "55"

def test_069():
    assert r("fn main() { let mut a = 1; let mut b = 2; let mut c = 3; a = b = c = 10; print_i32(a+b+c); }") == "30"

def test_070():
    assert r("fn main() { let mut x = 0; x = x + 1; x = x + 1; x = x + 1; print_i32(x); }") == "3"

def test_071():
    assert r("fn main() { let mut x = 10; x = x - 3; x = x - 3; print_i32(x); }") == "4"

def test_072():
    assert r("fn main() { let mut x = 2; x = x * 3; x = x * 3; print_i32(x); }") == "18"

def test_073():
    assert r("fn main() { let mut x = 100; x = x / 5; x = x / 4; print_i32(x); }") == "5"

def test_074():
    assert r("fn main() { let mut x = 7; x = x % 3; print_i32(x); }") == "1"

def test_075():
    assert r("fn main() { let mut x = 0; let mut y = 0; x = 5; y = x * 2; print_i32(y); }") == "10"

def test_076():
    assert r("fn main() { print_bool(1 < 2); }") == "true"

def test_077():
    assert r("fn main() { print_bool(2 < 1); }") == "false"

def test_078():
    assert r("fn main() { print_bool(1 <= 1); }") == "true"

def test_079():
    assert r("fn main() { print_bool(1 >= 1); }") == "true"

def test_080():
    assert r("fn main() { print_bool(1 == 1); print_bool(1 != 2); }") == "truetrue"

def test_081():
    assert r("fn main() { print_i32(-5); }") == "-5"

def test_082():
    assert r("fn main() { let x = 3; print_i32(-x); }") == "-3"

def test_083():
    assert r("fn main() { print_bool(!true); }") == "false"

def test_084():
    assert r("fn main() { print_bool(!false); }") == "true"

def test_085():
    assert r("fn main() { let x = 2; print_i32(-(x * 3)); }") == "-6"

def test_086():
    assert r("fn main() { print_f32(1.5); }") == "1.5"

def test_087():
    assert r("fn main() { let x: f32 = 1.0 + 2.0; print_f32(x); }") == "3.0"

def test_088():
    assert r("fn main() { let x: f32 = 1; print_f32(x); }") == "1.0"

def test_089():
    assert r("fn main() { let x: f32 = 2.0; let y: f32 = 3.0; print_f32(x * y); }") == "6.0"

def test_090():
    assert r("fn main() { let x: f32 = 10.0; let y: f32 = 4.0; print_f32(x / y); }") == "2.5"

def test_091():
    assert r("fn f() -> i32 { return 42; } fn main() { print_i32(f()); }") == "42"

def test_092():
    assert r("fn add(a: i32, b: i32) -> i32 { return a + b; } fn main() { print_i32(add(3, 4)); }") == "7"

def test_093():
    assert r("fn mul(a: i32, b: i32) -> i32 { return a * b; } fn main() { print_i32(mul(6, 7)); }") == "42"

def test_094():
    assert r("fn fib(n: i32) -> i32 { if n < 2 { return n; } return fib(n-1) + fib(n-2); } fn main() { print_i32(fib(10)); }") == "55"

def test_095():
    assert r("fn fact(n: i32) -> i32 { if n <= 1 { return 1; } return n * fact(n-1); } fn main() { print_i32(fact(5)); }") == "120"

def test_096():
    assert r("fn f(x: i32) -> i32 { let y = x + 1; return y * 2; } fn main() { print_i32(f(3)); }") == "8"

def test_097():
    assert r("fn g(a: i32, b: i32) -> i32 { if a > b { return a; } return b; } fn main() { print_i32(g(3, 5)); }") == "5"

def test_098():
    assert r("fn g(a: i32, b: i32) -> i32 { if a > b { return a; } return b; } fn main() { print_i32(g(7, 5)); }") == "7"

def test_099():
    assert r("struct P { x: i32, y: i32 } fn dist(p: P) -> i32 { return p.x + p.y; } fn main() { let p = P { x: 3, y: 4 }; print_i32(dist(p)); }") == "7"

def test_100():
    assert r("fn sum(n: i32) -> i32 { if n == 0 { return 0; } return n + sum(n-1); } fn main() { print_i32(sum(10)); }") == "55"
