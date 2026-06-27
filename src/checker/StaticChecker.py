from utils.AST import *
from utils.Visitor import BaseVisitor
from checker.StaticError import *
from typing import Any


def _name(n):
    return n.name if isinstance(n, Id) else n


def _types_equal(t1, t2):
    return type(t1) is type(t2) and (
        not hasattr(t1, '__dict__') or t1.__dict__ == t2.__dict__
    )


def _is_numeric(t):
    return isinstance(t, (IntType, FloatType))


def _coerce(t1, t2):
    if _types_equal(t1, t2):
        return t1
    if isinstance(t1, IntType) and isinstance(t2, FloatType):
        return FloatType()
    if isinstance(t1, FloatType) and isinstance(t2, IntType):
        return FloatType()
    return None


def _can_assign(target, source):
    """Directional: can source be used where target is expected? i32->f32 only."""
    if _types_equal(target, source):
        return True
    if isinstance(target, FloatType) and isinstance(source, IntType):
        return True
    return False


BUILTIN_NAMES = {
    "print_i32", "println_i32", "print_f32", "println_f32",
    "print_bool", "println_bool", "print_string", "println_string", "println"
}

BUILTIN_SIGS = {
    "print_i32":     ([IntType()],    VoidType()),
    "println_i32":   ([IntType()],    VoidType()),
    "print_f32":     ([FloatType()],  VoidType()),
    "println_f32":   ([FloatType()],  VoidType()),
    "print_bool":    ([BoolType()],   VoidType()),
    "println_bool":  ([BoolType()],   VoidType()),
    "print_string":  ([StringType()], VoidType()),
    "println_string":([StringType()], VoidType()),
    "println":       ([],             VoidType()),
}


class StaticChecker(BaseVisitor):
    def __init__(self, ast_obj=None):
        self.ast = ast_obj

    def check(self):
        self.visitProgram(self.ast, None)

    def visitProgram(self, ast: Program, o: Any) -> Any:
        structs = {}
        funcs = {}
        for decl in ast.decls:
            if isinstance(decl, StructDecl):
                sname = _name(decl.name)
                if sname in structs:
                    raise Redeclared("Struct", sname)
                structs[sname] = decl
        for decl in ast.decls:
            if isinstance(decl, FuncDecl):
                fname = _name(decl.name)
                if fname in funcs:
                    raise Redeclared("Function", fname)
                funcs[fname] = decl
        env = {
            'structs': structs, 'funcs': funcs,
            'scope_stack': [], 'params': {},
            'return_type': VoidType(), 'in_loop': 0,
        }
        for decl in ast.decls:
            if isinstance(decl, StructDecl):
                self.visitStructDecl(decl, env)
        for decl in ast.decls:
            if isinstance(decl, FuncDecl):
                self.visitFuncDecl(decl, env)
        return None

    def visitStructDecl(self, ast: StructDecl, o: Any) -> Any:
        seen = {}
        for field in ast.fields:
            fname = _name(field.name)
            if fname in seen:
                raise Redeclared("Member", fname)
            seen[fname] = True
        return None

    def visitFuncDecl(self, ast: FuncDecl, o: Any) -> Any:
        params = {}
        for p in ast.params:
            pname = _name(p.name)
            if pname in params:
                raise Redeclared("Parameter", pname)
            params[pname] = (p.var_type, False)
        env = dict(o)
        env['params'] = params
        env['return_type'] = ast.return_type
        env['scope_stack'] = []
        self.visitBlock(ast.body, env)
        return None

    def visitBlock(self, ast: Block, o: Any) -> Any:
        env = dict(o)
        env['scope_stack'] = list(o['scope_stack']) + [{}]
        for stmt in ast.stmts:
            result = self.visit(stmt, env)
            if result is not None:
                env = result
        return None

    def visitVarDecl(self, ast: VarDecl, o: Any) -> Any:
        vname = _name(ast.name)
        if vname in o['params']:
            raise Redeclared("Variable", vname)
        current_scope = o['scope_stack'][-1]
        if vname in current_scope:
            raise Redeclared("Variable", vname)
        declared_type = ast.var_type
        init_type = None
        if ast.init is not None:
            init_type = self.visit(ast.init, o)
        if declared_type is None and init_type is None:
            raise TypeCannotBeInferred(ast)
        if declared_type is None:
            var_type = init_type
        else:
            var_type = declared_type
            if init_type is not None:
                if _coerce(declared_type, init_type) is None:
                    raise TypeMismatchInStatement(ast)
        current_scope[vname] = (var_type, ast.is_mut)
        return o

    def visitExprStmt(self, ast: ExprStmt, o: Any) -> Any:
        self.visit(ast.expr, o)
        return None

    def visitIf(self, ast: If, o: Any) -> Any:
        cond_type = self.visit(ast.cond, o)
        if not isinstance(cond_type, BoolType):
            raise TypeMismatchInStatement(ast)
        self.visitBlock(ast.then_stmt, o)
        if ast.else_stmt is not None:
            if isinstance(ast.else_stmt, Block):
                self.visitBlock(ast.else_stmt, o)
            else:
                self.visitIf(ast.else_stmt, o)
        return None

    def visitWhile(self, ast: While, o: Any) -> Any:
        cond_type = self.visit(ast.cond, o)
        if not isinstance(cond_type, BoolType):
            raise TypeMismatchInStatement(ast)
        env = dict(o)
        env['in_loop'] = o['in_loop'] + 1
        self.visitBlock(ast.body, env)
        return None

    def visitFor(self, ast: For, o: Any) -> Any:
        start_type = self.visit(ast.start, o)
        end_type = self.visit(ast.end, o)
        if not isinstance(start_type, IntType):
            raise TypeMismatchInStatement(ast)
        if not isinstance(end_type, IntType):
            raise TypeMismatchInStatement(ast)
        env = dict(o)
        env['in_loop'] = o['in_loop'] + 1
        inner_scope = {_name(ast.var_name): (IntType(), False)}
        env['scope_stack'] = list(o['scope_stack']) + [inner_scope]
        for stmt in ast.body.stmts:
            self.visit(stmt, env)
        return None

    def visitSwitch(self, ast: Switch, o: Any) -> Any:
        expr_type = self.visit(ast.expr, o)
        if not isinstance(expr_type, (IntType, BoolType)):
            raise TypeMismatchInStatement(ast)
        for case in ast.cases:
            self.visitCase(case, o)
        if ast.default_stmt is not None:
            self.visitBlock(ast.default_stmt, o)
        return None

    def visitCase(self, ast: Case, o: Any) -> Any:
        self.visitBlock(ast.body, o)
        return None

    def visitBreak(self, ast: Break, o: Any) -> Any:
        if o['in_loop'] == 0:
            raise MustInLoop(ast)
        return None

    def visitContinue(self, ast: Continue, o: Any) -> Any:
        if o['in_loop'] == 0:
            raise MustInLoop(ast)
        return None

    def visitReturn(self, ast: Return, o: Any) -> Any:
        ret_type = o['return_type']
        if ast.expr is not None:
            expr_type = self.visit(ast.expr, o)
            if isinstance(ret_type, VoidType):
                raise TypeMismatchInStatement(ast)
            if not _can_assign(ret_type, expr_type):
                raise TypeMismatchInStatement(ast)
        else:
            if not isinstance(ret_type, VoidType):
                raise TypeMismatchInStatement(ast)
        return None

    def visitAssign(self, ast: Assign, o: Any):
        rhs_type = self.visit(ast.rhs, o)
        lhs_type = self.visit(ast.lhs, o)
        if not self._is_mutable(ast.lhs, o):
            raise CannotAssignToConstant(ast)
        if _coerce(lhs_type, rhs_type) is None:
            raise TypeMismatchInExpression(ast)
        return lhs_type

    def _is_mutable(self, expr, o):
        if isinstance(expr, Id):
            name = _name(expr.name)
            if name in o['params']:
                return False
            for scope in reversed(o['scope_stack']):
                if name in scope:
                    return scope[name][1]
            return False
        if isinstance(expr, ArrayCell):
            return self._is_mutable(expr.arr, o)
        if isinstance(expr, FieldAccess):
            return self._is_mutable(expr.obj, o)
        return False

    def visitBinaryOp(self, ast: BinaryOp, o: Any):
        lt = self.visit(ast.left, o)
        rt = self.visit(ast.right, o)
        op = ast.op
        if op in ('+', '-', '*', '/'):
            coerced = _coerce(lt, rt)
            if coerced is None or not _is_numeric(coerced):
                raise TypeMismatchInExpression(ast)
            return coerced
        if op == '%':
            if not isinstance(lt, IntType) or not isinstance(rt, IntType):
                raise TypeMismatchInExpression(ast)
            return IntType()
        if op in ('==', '!='):
            if _coerce(lt, rt) is None:
                raise TypeMismatchInExpression(ast)
            return BoolType()
        if op in ('<', '<=', '>', '>='):
            coerced = _coerce(lt, rt)
            if coerced is None or not _is_numeric(coerced):
                raise TypeMismatchInExpression(ast)
            return BoolType()
        if op in ('&&', '||'):
            if not isinstance(lt, BoolType) or not isinstance(rt, BoolType):
                raise TypeMismatchInExpression(ast)
            return BoolType()
        raise TypeMismatchInExpression(ast)

    def visitUnaryOp(self, ast: UnaryOp, o: Any):
        bt = self.visit(ast.body, o)
        if ast.op == '-':
            if not _is_numeric(bt):
                raise TypeMismatchInExpression(ast)
            return bt
        if ast.op == '!':
            if not isinstance(bt, BoolType):
                raise TypeMismatchInExpression(ast)
            return BoolType()
        raise TypeMismatchInExpression(ast)

    def visitCallExpr(self, ast: CallExpr, o: Any):
        fname = _name(ast.name)
        if fname in BUILTIN_NAMES:
            param_types, ret_type = BUILTIN_SIGS[fname]
            if len(ast.args) != len(param_types):
                raise TypeMismatchInExpression(ast)
            for arg, pt in zip(ast.args, param_types):
                if _coerce(pt, self.visit(arg, o)) is None:
                    raise TypeMismatchInExpression(ast)
            return ret_type
        if fname not in o['funcs']:
            raise UndeclaredFunction(fname)
        func_decl = o['funcs'][fname]
        if len(ast.args) != len(func_decl.params):
            raise TypeMismatchInExpression(ast)
        for arg, param in zip(ast.args, func_decl.params):
            if _coerce(param.var_type, self.visit(arg, o)) is None:
                raise TypeMismatchInExpression(ast)
        return func_decl.return_type

    def visitId(self, ast: Id, o: Any):
        name = _name(ast.name)
        if name in o['params']:
            return o['params'][name][0]
        for scope in reversed(o['scope_stack']):
            if name in scope:
                return scope[name][0]
        raise UndeclaredIdentifier(name)

    def visitArrayCell(self, ast: ArrayCell, o: Any):
        arr_type = self.visit(ast.arr, o)
        idx_type = self.visit(ast.idx, o)
        if not isinstance(arr_type, ArrayType):
            raise TypeMismatchInExpression(ast)
        if not isinstance(idx_type, IntType):
            raise TypeMismatchInExpression(ast)
        return arr_type.element_type

    def visitFieldAccess(self, ast: FieldAccess, o: Any):
        obj_type = self.visit(ast.obj, o)
        if not isinstance(obj_type, StructType):
            raise TypeMismatchInExpression(ast)
        sname = _name(obj_type.name)
        if sname not in o['structs']:
            raise UndeclaredStruct(sname)
        field_name = _name(ast.field)
        for field in o['structs'][sname].fields:
            if _name(field.name) == field_name:
                return field.var_type
        raise TypeMismatchInExpression(ast)

    def visitStructInit(self, ast: StructInit, o: Any):
        sname = _name(ast.name)
        if sname not in o['structs']:
            raise UndeclaredStruct(sname)
        field_map = {_name(f.name): f.var_type for f in o['structs'][sname].fields}
        for init in ast.initializers:
            fname = _name(init.name)
            if fname not in field_map:
                raise TypeMismatchInExpression(ast)
            if _coerce(field_map[fname], self.visit(init.expr, o)) is None:
                raise TypeMismatchInExpression(ast)
        return StructType(sname)

    def visitFieldInit(self, ast: FieldInit, o: Any):
        return self.visit(ast.expr, o)

    def visitIntLiteral(self, ast: IntLiteral, o: Any): return IntType()
    def visitFloatLiteral(self, ast: FloatLiteral, o: Any): return FloatType()
    def visitBoolLiteral(self, ast: BoolLiteral, o: Any): return BoolType()
    def visitStringLiteral(self, ast: StringLiteral, o: Any): return StringType()

    def visitArrayLiteral(self, ast: ArrayLiteral, o: Any):
        if not ast.elements:
            raise TypeCannotBeInferred(ast)
        first_type = self.visit(ast.elements[0], o)
        for elem in ast.elements[1:]:
            if _coerce(first_type, self.visit(elem, o)) is None:
                raise TypeMismatchInExpression(ast)
        return ArrayType(first_type, len(ast.elements))

    def visitIntType(self, ast, o): return IntType()
    def visitFloatType(self, ast, o): return FloatType()
    def visitBoolType(self, ast, o): return BoolType()
    def visitStringType(self, ast, o): return StringType()
    def visitVoidType(self, ast, o): return VoidType()
    def visitArrayType(self, ast, o): return ast
    def visitStructType(self, ast, o): return ast
