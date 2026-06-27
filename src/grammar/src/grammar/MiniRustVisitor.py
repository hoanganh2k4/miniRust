# Generated from src/grammar/MiniRust.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MiniRustParser import MiniRustParser
else:
    from MiniRustParser import MiniRustParser

# This class defines a complete generic visitor for a parse tree produced by MiniRustParser.

class MiniRustVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MiniRustParser#program.
    def visitProgram(self, ctx:MiniRustParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#topLevelDecl.
    def visitTopLevelDecl(self, ctx:MiniRustParser.TopLevelDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#structDecl.
    def visitStructDecl(self, ctx:MiniRustParser.StructDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#fieldList.
    def visitFieldList(self, ctx:MiniRustParser.FieldListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#fieldDecl.
    def visitFieldDecl(self, ctx:MiniRustParser.FieldDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#typeSpec.
    def visitTypeSpec(self, ctx:MiniRustParser.TypeSpecContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#funcDecl.
    def visitFuncDecl(self, ctx:MiniRustParser.FuncDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#paramList.
    def visitParamList(self, ctx:MiniRustParser.ParamListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#param.
    def visitParam(self, ctx:MiniRustParser.ParamContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#block.
    def visitBlock(self, ctx:MiniRustParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#blockItem.
    def visitBlockItem(self, ctx:MiniRustParser.BlockItemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#varDecl.
    def visitVarDecl(self, ctx:MiniRustParser.VarDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#statement.
    def visitStatement(self, ctx:MiniRustParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#exprStmt.
    def visitExprStmt(self, ctx:MiniRustParser.ExprStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#ifStmt.
    def visitIfStmt(self, ctx:MiniRustParser.IfStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#whileStmt.
    def visitWhileStmt(self, ctx:MiniRustParser.WhileStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#forStmt.
    def visitForStmt(self, ctx:MiniRustParser.ForStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#switchStmt.
    def visitSwitchStmt(self, ctx:MiniRustParser.SwitchStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#caseClause.
    def visitCaseClause(self, ctx:MiniRustParser.CaseClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#defaultClause.
    def visitDefaultClause(self, ctx:MiniRustParser.DefaultClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#returnStmt.
    def visitReturnStmt(self, ctx:MiniRustParser.ReturnStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#breakStmt.
    def visitBreakStmt(self, ctx:MiniRustParser.BreakStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#continueStmt.
    def visitContinueStmt(self, ctx:MiniRustParser.ContinueStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#literal.
    def visitLiteral(self, ctx:MiniRustParser.LiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#expr.
    def visitExpr(self, ctx:MiniRustParser.ExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#assignExpr.
    def visitAssignExpr(self, ctx:MiniRustParser.AssignExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#orExpr.
    def visitOrExpr(self, ctx:MiniRustParser.OrExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#andExpr.
    def visitAndExpr(self, ctx:MiniRustParser.AndExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#eqExpr.
    def visitEqExpr(self, ctx:MiniRustParser.EqExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#relExpr.
    def visitRelExpr(self, ctx:MiniRustParser.RelExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#addExpr.
    def visitAddExpr(self, ctx:MiniRustParser.AddExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#mulExpr.
    def visitMulExpr(self, ctx:MiniRustParser.MulExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#unaryExpr.
    def visitUnaryExpr(self, ctx:MiniRustParser.UnaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#postfixExpr.
    def visitPostfixExpr(self, ctx:MiniRustParser.PostfixExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#argList.
    def visitArgList(self, ctx:MiniRustParser.ArgListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#atom.
    def visitAtom(self, ctx:MiniRustParser.AtomContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#initList.
    def visitInitList(self, ctx:MiniRustParser.InitListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniRustParser#initField.
    def visitInitField(self, ctx:MiniRustParser.InitFieldContext):
        return self.visitChildren(ctx)



del MiniRustParser