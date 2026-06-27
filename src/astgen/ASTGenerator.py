import sys
import os
from antlr4 import *

sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "grammar"))

from MiniRustVisitor import MiniRustVisitor
from MiniRustParser import MiniRustParser
from utils.AST import *


class ASTGenerator(MiniRustVisitor):

    def visitProgram(self, ctx: MiniRustParser.ProgramContext):
        structs = [self.visit(d) for d in ctx.structDecl()]
        funcs = [self.visit(d) for d in ctx.funcDecl()]
        return Program(structs + funcs)

    def visitStructDecl(self, ctx: MiniRustParser.StructDeclContext):
        name = ctx.ID().getText()
        fields = self.visit(ctx.fieldList())
        return StructDecl(name, fields)

    def visitFieldList(self, ctx: MiniRustParser.FieldListContext):
        return [self.visit(f) for f in ctx.fieldDecl()]

    def visitFieldDecl(self, ctx: MiniRustParser.FieldDeclContext):
        name = ctx.ID().getText()
        var_type = self.visit(ctx.typeSpec())
        return VarDecl(name, var_type, None, False)

    def visitTypeSpec(self, ctx: MiniRustParser.TypeSpecContext):
        if ctx.I32():
            return IntType()
        if ctx.F32():
            return FloatType()
        if ctx.BOOL_TYPE():
            return BoolType()
        if ctx.VOID():
            return VoidType()
        if ctx.STRING_TYPE():
            return StringType()
        if ctx.LBRACKET():
            elem_type = self.visit(ctx.typeSpec())
            size = int(ctx.INT_LIT().getText())
            return ArrayType(elem_type, size)
        return StructType(ctx.ID().getText())

    def visitFuncDecl(self, ctx: MiniRustParser.FuncDeclContext):
        name = ctx.ID().getText()
        params = self.visit(ctx.paramList())
        return_type = self.visit(ctx.typeSpec()) if ctx.ARROW() else VoidType()
        body = self.visit(ctx.block())
        return FuncDecl(name, params, return_type, body)

    def visitParamList(self, ctx: MiniRustParser.ParamListContext):
        return [self.visit(p) for p in ctx.param()]

    def visitParam(self, ctx: MiniRustParser.ParamContext):
        name = ctx.ID().getText()
        var_type = self.visit(ctx.typeSpec())
        return VarDecl(name, var_type, None, False)

    def visitBlock(self, ctx: MiniRustParser.BlockContext):
        stmts = [self.visit(item) for item in ctx.blockItem()]
        return Block(stmts)

    def visitBlockItem(self, ctx: MiniRustParser.BlockItemContext):
        if ctx.varDecl():
            return self.visit(ctx.varDecl())
        return self.visit(ctx.statement())

    def visitVarDecl(self, ctx: MiniRustParser.VarDeclContext):
        is_mut = ctx.MUT() is not None
        name = ctx.ID().getText()
        var_type = self.visit(ctx.typeSpec()) if ctx.typeSpec() else None
        init = self.visit(ctx.expr()) if ctx.expr() else None
        return VarDecl(name, var_type, init, is_mut)

    def visitStatement(self, ctx: MiniRustParser.StatementContext):
        if ctx.exprStmt(): return self.visit(ctx.exprStmt())
        if ctx.ifStmt(): return self.visit(ctx.ifStmt())
        if ctx.whileStmt(): return self.visit(ctx.whileStmt())
        if ctx.forStmt(): return self.visit(ctx.forStmt())
        if ctx.switchStmt(): return self.visit(ctx.switchStmt())
        if ctx.returnStmt(): return self.visit(ctx.returnStmt())
        if ctx.breakStmt(): return self.visit(ctx.breakStmt())
        if ctx.continueStmt(): return self.visit(ctx.continueStmt())
        return self.visit(ctx.block())

    def visitExprStmt(self, ctx: MiniRustParser.ExprStmtContext):
        return ExprStmt(self.visit(ctx.expr()))

    def visitIfStmt(self, ctx: MiniRustParser.IfStmtContext):
        cond = self.visit(ctx.expr())
        blocks = ctx.block()
        then_block = self.visit(blocks[0])
        else_stmt = None
        if ctx.ELSE():
            if ctx.ifStmt():
                else_stmt = self.visit(ctx.ifStmt())
            else:
                else_stmt = self.visit(blocks[1])
        return If(cond, then_block, else_stmt)

    def visitWhileStmt(self, ctx: MiniRustParser.WhileStmtContext):
        cond = self.visit(ctx.expr())
        body = self.visit(ctx.block())
        return While(cond, body)

    def visitForStmt(self, ctx: MiniRustParser.ForStmtContext):
        var_name = ctx.ID().getText()
        start = self.visit(ctx.expr(0))
        end = self.visit(ctx.expr(1))
        body = self.visit(ctx.block())
        return For(var_name, start, end, body)

    def visitSwitchStmt(self, ctx: MiniRustParser.SwitchStmtContext):
        expr = self.visit(ctx.expr())
        cases = [self.visit(c) for c in ctx.caseClause()]
        default_ctx = ctx.defaultClause()
        default_block = self.visit(default_ctx) if default_ctx else Block([])
        return Switch(expr, cases, default_block)

    def visitCaseClause(self, ctx: MiniRustParser.CaseClauseContext):
        value = self.visit(ctx.literal())
        stmts = [self.visit(s) for s in ctx.statement()]
        return Case(value, Block(stmts))

    def visitDefaultClause(self, ctx: MiniRustParser.DefaultClauseContext):
        stmts = [self.visit(s) for s in ctx.statement()]
        return Block(stmts)

    def visitReturnStmt(self, ctx: MiniRustParser.ReturnStmtContext):
        expr = self.visit(ctx.expr()) if ctx.expr() else None
        return Return(expr)

    def visitBreakStmt(self, ctx: MiniRustParser.BreakStmtContext):
        return Break()

    def visitContinueStmt(self, ctx: MiniRustParser.ContinueStmtContext):
        return Continue()

    def visitLiteral(self, ctx: MiniRustParser.LiteralContext):
        if ctx.INT_LIT():
            return IntLiteral(int(ctx.INT_LIT().getText()))
        if ctx.FLOAT_LIT():
            return FloatLiteral(float(ctx.FLOAT_LIT().getText()))
        if ctx.TRUE():
            return BoolLiteral(True)
        return BoolLiteral(False)

    def visitExpr(self, ctx: MiniRustParser.ExprContext):
        return self.visit(ctx.assignExpr())

    def visitAssignExpr(self, ctx: MiniRustParser.AssignExprContext):
        if ctx.ASSIGN():
            return Assign(self.visitLvalue(ctx.lvalue()), self.visit(ctx.assignExpr()))
        return self.visit(ctx.orExpr())

    def visitLvalue(self, ctx: MiniRustParser.LvalueContext):
        if ctx.lvalue():
            base = self.visitLvalue(ctx.lvalue())
            if ctx.DOT():
                return FieldAccess(base, ctx.ID().getText())
            return ArrayCell(base, self.visit(ctx.expr()))
        return Id(ctx.ID().getText())

    def visitOrExpr(self, ctx: MiniRustParser.OrExprContext):
        if ctx.OR():
            left = self.visit(ctx.orExpr())
            right = self.visit(ctx.andExpr())
            return BinaryOp('||', left, right)
        return self.visit(ctx.andExpr())

    def visitAndExpr(self, ctx: MiniRustParser.AndExprContext):
        if ctx.AND():
            left = self.visit(ctx.andExpr())
            right = self.visit(ctx.eqExpr())
            return BinaryOp('&&', left, right)
        return self.visit(ctx.eqExpr())

    def visitEqExpr(self, ctx: MiniRustParser.EqExprContext):
        rel_exprs = ctx.relExpr()
        if ctx.EQEQ():
            return BinaryOp('==', self.visit(rel_exprs[0]), self.visit(rel_exprs[1]))
        if ctx.NEQ():
            return BinaryOp('!=', self.visit(rel_exprs[0]), self.visit(rel_exprs[1]))
        return self.visit(rel_exprs[0])

    def visitRelExpr(self, ctx: MiniRustParser.RelExprContext):
        add_exprs = ctx.addExpr()
        if ctx.LT():
            return BinaryOp('<', self.visit(add_exprs[0]), self.visit(add_exprs[1]))
        if ctx.LEQ():
            return BinaryOp('<=', self.visit(add_exprs[0]), self.visit(add_exprs[1]))
        if ctx.GT():
            return BinaryOp('>', self.visit(add_exprs[0]), self.visit(add_exprs[1]))
        if ctx.GEQ():
            return BinaryOp('>=', self.visit(add_exprs[0]), self.visit(add_exprs[1]))
        return self.visit(add_exprs[0])

    def visitAddExpr(self, ctx: MiniRustParser.AddExprContext):
        if ctx.PLUS():
            return BinaryOp('+', self.visit(ctx.addExpr()), self.visit(ctx.mulExpr()))
        if ctx.MINUS():
            return BinaryOp('-', self.visit(ctx.addExpr()), self.visit(ctx.mulExpr()))
        return self.visit(ctx.mulExpr())

    def visitMulExpr(self, ctx: MiniRustParser.MulExprContext):
        if ctx.STAR():
            return BinaryOp('*', self.visit(ctx.mulExpr()), self.visit(ctx.unaryExpr()))
        if ctx.SLASH():
            return BinaryOp('/', self.visit(ctx.mulExpr()), self.visit(ctx.unaryExpr()))
        if ctx.PERCENT():
            return BinaryOp('%', self.visit(ctx.mulExpr()), self.visit(ctx.unaryExpr()))
        return self.visit(ctx.unaryExpr())

    def visitUnaryExpr(self, ctx: MiniRustParser.UnaryExprContext):
        if ctx.MINUS():
            return UnaryOp('-', self.visit(ctx.unaryExpr()))
        if ctx.NOT():
            return UnaryOp('!', self.visit(ctx.unaryExpr()))
        return self.visit(ctx.postfixExpr())

    def visitPostfixExpr(self, ctx: MiniRustParser.PostfixExprContext):
        if ctx.atom():
            return self.visit(ctx.atom())
        base = self.visit(ctx.postfixExpr())
        if ctx.LBRACKET():
            return ArrayCell(base, self.visit(ctx.expr()))
        return FieldAccess(base, ctx.ID().getText())

    def visitAtom(self, ctx: MiniRustParser.AtomContext):
        if ctx.INT_LIT():
            return IntLiteral(int(ctx.INT_LIT().getText()))
        if ctx.FLOAT_LIT():
            return FloatLiteral(float(ctx.FLOAT_LIT().getText()))
        if ctx.TRUE():
            return BoolLiteral(True)
        if ctx.FALSE():
            return BoolLiteral(False)
        if ctx.STRING_LIT():
            return StringLiteral(ctx.STRING_LIT().getText())
        if ctx.argList() is not None:
            # ID LPAREN argList RPAREN — function call
            return CallExpr(ctx.ID().getText(), [self.visit(e) for e in ctx.argList().expr()])
        if ctx.LBRACE():
            return StructInit(ctx.ID().getText(), self.visit(ctx.initList()))
        if ctx.LBRACKET():
            return ArrayLiteral([self.visit(e) for e in ctx.expr()])
        if ctx.LPAREN():
            return self.visit(ctx.expr(0))
        return Id(ctx.ID().getText())

    def visitInitList(self, ctx: MiniRustParser.InitListContext):
        return [self.visit(f) for f in ctx.initField()]

    def visitInitField(self, ctx: MiniRustParser.InitFieldContext):
        name = ctx.ID().getText()
        expr = self.visit(ctx.expr())
        return FieldInit(name, expr)

    def visitArgList(self, ctx: MiniRustParser.ArgListContext):
        return [self.visit(e) for e in ctx.expr()]
