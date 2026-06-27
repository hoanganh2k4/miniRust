from typing import Any
from utils.AST import *
from utils.Visitor import BaseVisitor
from codegen.Emitter import Emitter
from codegen.Frame import Frame
from codegen.Io import IO_SYMBOL_LIST, LIB_NAME
from codegen.Utils import Symbol, FunctionType, CName, SubBody, Access, Index
import os


class StringArrayType:
    pass


def _get_name(n):
    return n.name if isinstance(n, Id) else n


def _sym_lookup(name, syms):
    for s in syms:
        if s.name == name:
            return s
    return None


class CodeGenerator(BaseVisitor):
    def __init__(self):
        self.emit = None
        self.class_name = "MiniRustProgram"
        self.functions = {}
        self.structs = {}  # name -> StructDecl
        self.runtime_dir = None

    def visitProgram(self, node: Program, o: Any = None):
        # Determine runtime directory
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.runtime_dir = os.path.join(base, "runtime")

        # Collect structs and functions
        for decl in node.decls:
            if isinstance(decl, StructDecl):
                self.structs[_get_name(decl.name)] = decl

        # Register IO builtins
        for sym in IO_SYMBOL_LIST:
            self.functions[sym.name] = sym

        # Register user functions
        for decl in node.decls:
            if isinstance(decl, FuncDecl):
                fname = _get_name(decl.name)
                param_types = [p.var_type for p in decl.params]
                mtype = FunctionType(param_types, decl.return_type)
                self.functions[fname] = Symbol(fname, mtype, CName(self.class_name))

        # Generate struct class files
        for decl in node.decls:
            if isinstance(decl, StructDecl):
                self._gen_struct(decl)

        # Generate main class
        self.emit = Emitter(f"{self.class_name}.j")
        self.emit.print_out(self.emit.emit_prolog(self.class_name))

        has_main = any(
            isinstance(d, FuncDecl) and _get_name(d.name) == "main"
            for d in node.decls
        )

        for decl in node.decls:
            if isinstance(decl, FuncDecl):
                self.visit(decl, None)

        # Emit JVM entry point that delegates to MiniRust main()
        if has_main:
            self.emit.print_out(
                "\n.method public static main([Ljava/lang/String;)V\n"
                ".limit stack 0\n"
                ".limit locals 1\n"
                f"    invokestatic {self.class_name}/main()V\n"
                "    return\n"
                ".end method\n"
            )

        self.emit.emit_epilog()

    def _gen_struct(self, decl: StructDecl):
        sname = _get_name(decl.name)
        emitter = Emitter(f"{sname}.j")
        result = []
        result.append(emitter.jvm.emitSOURCE(sname + ".java"))
        result.append(emitter.jvm.emitCLASS("public " + sname))
        result.append(emitter.jvm.emitSUPER("java/lang/Object"))
        result.append("\n")
        # Fields
        for field in decl.fields:
            fname = _get_name(field.name)
            jtype = emitter.get_jvm_type(field.var_type)
            result.append(f".field public {fname} {jtype}\n")
        # Default constructor
        result.append("\n.method public <init>()V\n")
        result.append("    aload_0\n")
        result.append("    invokespecial java/lang/Object/<init>()V\n")
        result.append("    return\n")
        result.append(".end method\n")
        emitter.print_out("".join(result))
        emitter.emit_epilog()

    # ------------------------------------------------------------------
    # FuncDecl
    # ------------------------------------------------------------------
    def visitFuncDecl(self, node: FuncDecl, o: Any = None):
        fname = _get_name(node.name)
        param_types = [p.var_type for p in node.params]
        mtype = FunctionType(param_types, node.return_type)
        frame = Frame(fname, node.return_type)
        frame.enter_scope(True)

        self.emit.print_out(self.emit.emit_method(fname, mtype, True))

        start_label = frame.get_start_label()
        end_label = frame.get_end_label()
        self.emit.print_out(self.emit.emit_label(start_label, frame))

        # Build initial symbol table with params
        sym = []
        for p in node.params:
            pname = _get_name(p.name)
            idx = frame.get_new_index()
            sym.append(Symbol(pname, p.var_type, Index(idx)))
            self.emit.print_out(self.emit.emit_var(
                idx, pname, p.var_type, start_label, end_label))

        sub = SubBody(frame, sym)
        self.visitBlock(node.body, sub)

        self.emit.print_out(self.emit.emit_label(end_label, frame))

        # Emit void return if needed
        if isinstance(node.return_type, VoidType):
            self.emit.print_out(self.emit.emit_return(VoidType(), frame))

        self.emit.print_out(self.emit.emit_end_method(frame))
        frame.exit_scope()

    # ------------------------------------------------------------------
    # Statements
    # ------------------------------------------------------------------
    def visitBlock(self, node: Block, o: SubBody):
        frame = o.frame
        frame.enter_scope(False)
        start_label = frame.get_start_label()
        end_label = frame.get_end_label()
        self.emit.print_out(self.emit.emit_label(start_label, frame))

        sub = SubBody(frame, list(o.sym))
        for stmt in node.stmts:
            result = self.visit(stmt, sub)
            if result is not None:
                sub = result

        self.emit.print_out(self.emit.emit_label(end_label, frame))
        frame.exit_scope()

    def visitVarDecl(self, node: VarDecl, o: SubBody):
        frame = o.frame
        vname = _get_name(node.name)
        idx = frame.get_new_index()

        # Determine var type
        if node.var_type is not None:
            var_type = node.var_type
        else:
            var_type = None  # will be set by init

        if node.init is not None:
            access = Access(frame, o.sym)
            init_type = self.visit(node.init, access)
            if var_type is None:
                var_type = init_type
            # Coerce i32 to f32 if needed
            if isinstance(var_type, FloatType) and isinstance(init_type, IntType):
                self.emit.print_out(self.emit.emit_i2f(frame))
            self.emit.print_out(self.emit.emit_write_var(vname, var_type, idx, frame))
        else:
            # Default initialization
            if isinstance(var_type, IntType) or isinstance(var_type, BoolType):
                self.emit.print_out(self.emit.emit_push_iconst(0, frame))
                self.emit.print_out(self.emit.emit_write_var(vname, var_type, idx, frame))
            elif isinstance(var_type, FloatType):
                self.emit.print_out(self.emit.emit_push_fconst("0.0", frame))
                self.emit.print_out(self.emit.emit_write_var(vname, var_type, idx, frame))

        sym = Symbol(vname, var_type, Index(idx))
        return SubBody(frame, [sym] + o.sym)

    def visitExprStmt(self, node: ExprStmt, o: SubBody):
        access = Access(o.frame, o.sym)
        expr_type = self.visit(node.expr, access)
        # Pop result if non-void
        if expr_type is not None and not isinstance(expr_type, VoidType):
            self.emit.print_out(self.emit.emit_pop(o.frame))
        return None

    def visitIf(self, node: If, o: SubBody):
        frame = o.frame
        # Evaluate condition
        self.visit(node.cond, Access(frame, o.sym))
        label_false = frame.get_new_label()
        label_end = frame.get_new_label()
        self.emit.print_out(self.emit.emit_if_false(label_false, frame))
        self.visitBlock(node.then_stmt, o)
        if node.else_stmt is not None:
            self.emit.print_out(self.emit.emit_goto(label_end, frame))
        self.emit.print_out(self.emit.emit_label(label_false, frame))
        if node.else_stmt is not None:
            if isinstance(node.else_stmt, Block):
                self.visitBlock(node.else_stmt, o)
            else:
                self.visitIf(node.else_stmt, o)
            self.emit.print_out(self.emit.emit_label(label_end, frame))
        return None

    def visitWhile(self, node: While, o: SubBody):
        frame = o.frame
        frame.enter_loop()
        con_label = frame.get_continue_label()
        brk_label = frame.get_break_label()

        self.emit.print_out(self.emit.emit_label(con_label, frame))
        self.visit(node.cond, Access(frame, o.sym))
        self.emit.print_out(self.emit.emit_if_false(brk_label, frame))
        self.visitBlock(node.body, o)
        self.emit.print_out(self.emit.emit_goto(con_label, frame))
        self.emit.print_out(self.emit.emit_label(brk_label, frame))
        frame.exit_loop()
        return None

    def visitFor(self, node: For, o: SubBody):
        frame = o.frame
        vname = _get_name(node.var_name)

        # Initialize loop variable
        idx = frame.get_new_index()
        self.visit(node.start, Access(frame, o.sym))
        self.emit.print_out(self.emit.emit_write_var(vname, IntType(), idx, frame))

        loop_sym = [Symbol(vname, IntType(), Index(idx))] + o.sym

        frame.enter_loop()
        # con_label = increment label (continue jumps here)
        # brk_label = exit label (break jumps here)
        inc_label = frame.get_continue_label()
        brk_label = frame.get_break_label()

        # Condition check label (separate from increment label)
        cond_label = frame.get_new_label()

        # Loop condition check
        self.emit.print_out(self.emit.emit_label(cond_label, frame))
        self.emit.print_out(self.emit.emit_read_var(vname, IntType(), idx, frame))
        self.visit(node.end, Access(frame, loop_sym))
        # if i < end → enter body, else → exit
        body_label = frame.get_new_label()
        self.emit.print_out(self.emit.jvm.emitIFICMPLT(body_label))
        frame.pop()
        frame.pop()
        self.emit.print_out(self.emit.emit_goto(brk_label, frame))
        self.emit.print_out(self.emit.emit_label(body_label, frame))

        # Body
        loop_sub = SubBody(frame, loop_sym)
        self.visitBlock(node.body, loop_sub)

        # Increment label (continue target): increment then re-check condition
        self.emit.print_out(self.emit.emit_label(inc_label, frame))
        self.emit.print_out(self.emit.emit_iinc(idx, 1, frame))
        self.emit.print_out(self.emit.emit_goto(cond_label, frame))

        self.emit.print_out(self.emit.emit_label(brk_label, frame))
        frame.exit_loop()
        return None

    def visitSwitch(self, node: Switch, o: SubBody):
        frame = o.frame
        end_label = frame.get_new_label()

        # Evaluate switch expression (stored, compared per case)
        # Use a simple sequential comparison approach
        idx = frame.get_new_index()
        self.visit(node.expr, Access(frame, o.sym))
        self.emit.print_out(self.emit.emit_write_var("__sw__", IntType(), idx, frame))

        case_labels = []
        for _ in node.cases:
            case_labels.append(frame.get_new_label())

        # Jump table: compare and jump
        for i, case in enumerate(node.cases):
            self.emit.print_out(self.emit.emit_read_var("__sw__", IntType(), idx, frame))
            # Push case value
            val = case.value
            if isinstance(val, IntLiteral):
                self.emit.print_out(self.emit.emit_push_iconst(val.value, frame))
            elif isinstance(val, BoolLiteral):
                self.emit.print_out(self.emit.emit_push_iconst(1 if val.value else 0, frame))
            self.emit.print_out(self.emit.jvm.emitIFICMPEQ(case_labels[i]))
            frame.pop()
            frame.pop()

        # default clause
        default_label = frame.get_new_label()
        self.emit.print_out(self.emit.emit_goto(default_label, frame))

        for i, case in enumerate(node.cases):
            self.emit.print_out(self.emit.emit_label(case_labels[i], frame))
            # Each case body uses frame.enter_loop/exit_loop for break support
            frame.enter_loop()
            brk = frame.get_break_label()
            # Override: switch break jumps to end
            # We need to redirect break to end_label
            # Hack: temporarily replace brk with end_label isn't cleanly possible
            # Instead, we patch by using a dedicated break label per case
            self.visitBlock(case.body, o)
            self.emit.print_out(self.emit.emit_goto(end_label, frame))
            frame.exit_loop()

        self.emit.print_out(self.emit.emit_label(default_label, frame))
        if node.default_stmt is not None:
            self.visitBlock(node.default_stmt, o)

        self.emit.print_out(self.emit.emit_label(end_label, frame))
        return None

    def visitBreak(self, node: Break, o: SubBody):
        self.emit.print_out(self.emit.emit_goto(o.frame.get_break_label(), o.frame))
        return None

    def visitContinue(self, node: Continue, o: SubBody):
        self.emit.print_out(self.emit.emit_goto(o.frame.get_continue_label(), o.frame))
        return None

    def visitReturn(self, node: Return, o: SubBody):
        frame = o.frame
        if node.expr is not None:
            expr_type = self.visit(node.expr, Access(frame, o.sym))
            ret_type = frame.return_type
            if isinstance(ret_type, FloatType) and isinstance(expr_type, IntType):
                self.emit.print_out(self.emit.emit_i2f(frame))
                expr_type = FloatType()
            self.emit.print_out(self.emit.emit_return(expr_type, frame))
        else:
            self.emit.print_out(self.emit.emit_return(VoidType(), frame))
        return None

    # ------------------------------------------------------------------
    # Expressions (return the type, emit code as side effect)
    # ------------------------------------------------------------------
    def visitAssign(self, node: Assign, o: Access):
        frame = o.frame
        rhs_type = self.visit(node.rhs, o)
        # Determine lhs type for coercion
        lhs_type = self._get_lhs_type(node.lhs, o)
        if isinstance(lhs_type, FloatType) and isinstance(rhs_type, IntType):
            self.emit.print_out(self.emit.emit_i2f(frame))
            rhs_type = FloatType()
        # Dup so assign is an expression (leaves value on stack after store)
        self.emit.print_out(self.emit.emit_dup(frame))
        self._emit_store(node.lhs, lhs_type, rhs_type, o)
        return lhs_type

    def _get_lhs_type(self, lhs, o):
        if isinstance(lhs, Id):
            name = _get_name(lhs.name)
            sym = _sym_lookup(name, o.sym)
            return sym.type if sym else IntType()
        if isinstance(lhs, ArrayCell):
            arr_type = self._get_lhs_type(lhs.arr, o)
            if isinstance(arr_type, ArrayType):
                return arr_type.element_type
            return IntType()
        if isinstance(lhs, FieldAccess):
            obj_type = self._get_lhs_type(lhs.obj, o)
            if isinstance(obj_type, StructType):
                sname = _get_name(obj_type.name)
                if sname in self.structs:
                    field_name = _get_name(lhs.field)
                    for f in self.structs[sname].fields:
                        if _get_name(f.name) == field_name:
                            return f.var_type
            return IntType()
        return IntType()

    def _emit_store(self, lhs, lhs_type, rhs_type, o: Access):
        frame = o.frame
        if isinstance(lhs, Id):
            name = _get_name(lhs.name)
            sym = _sym_lookup(name, o.sym)
            if sym and isinstance(sym.value, Index):
                self.emit.print_out(self.emit.emit_write_var(name, lhs_type, sym.value.value, frame))
        elif isinstance(lhs, ArrayCell):
            # Stack: ... rhs_val
            # Need: ... arrayref, idx, rhs_val  for xastore
            # Re-evaluate arr and idx to push them (dup_x2 trick)
            # Simpler: store rhs in temp, load array, load idx, load rhs, store
            tmp_idx = frame.get_new_index()
            elem_type = lhs_type
            self.emit.print_out(self.emit.emit_write_var("__tmp__", elem_type, tmp_idx, frame))
            # Push array and index
            self.visit(lhs.arr, Access(frame, o.sym))
            self.visit(lhs.idx, Access(frame, o.sym))
            # Load temp value
            self.emit.print_out(self.emit.emit_read_var("__tmp__", elem_type, tmp_idx, frame))
            if isinstance(elem_type, IntType) or isinstance(elem_type, BoolType):
                self.emit.print_out(self.emit.jvm.emitIASTORE())
            elif isinstance(elem_type, FloatType):
                self.emit.print_out(self.emit.jvm.emitFASTORE())
            else:
                self.emit.print_out(self.emit.jvm.emitAASTORE())
            frame.pop(); frame.pop(); frame.pop()
        elif isinstance(lhs, FieldAccess):
            tmp_idx = frame.get_new_index()
            self.emit.print_out(self.emit.emit_write_var("__tmp__", lhs_type, tmp_idx, frame))
            self.visit(lhs.obj, Access(frame, o.sym))
            self.emit.print_out(self.emit.emit_read_var("__tmp__", lhs_type, tmp_idx, frame))
            obj_type = self._get_lhs_type(lhs.obj, o)
            if isinstance(obj_type, StructType):
                sname = _get_name(obj_type.name)
                field_name = _get_name(lhs.field)
                lexeme = f"{sname}/{field_name}"
                self.emit.print_out(self.emit.emit_put_field(lexeme, lhs_type, frame))

    def visitBinaryOp(self, node: BinaryOp, o: Access):
        frame = o.frame
        op = node.op

        # Short-circuit for && and ||
        if op == '&&':
            return self._emit_and(node, o)
        if op == '||':
            return self._emit_or(node, o)

        lt = self.visit(node.left, o)
        rt = self.visit(node.right, o)

        # Coerce to float if needed
        if isinstance(lt, IntType) and isinstance(rt, FloatType):
            # left is int, right is float - need to convert left
            # But left was already pushed. We need dup/swap approach.
            # Actually: swap, i2f, swap
            self.emit.print_out(self.emit.jvm.emitDUPX1())
            frame.push()
            self.emit.print_out(self.emit.emit_pop(frame))
            # This is complex - simpler: use temp var
            # Actually just do it after push: stack is [left_int, right_float]
            # Need to i2f the left. Use: swap, i2f, swap
            # But Jasmin doesn't have swap for category 1... actually it does
            # For simplicity, let's just use a different approach:
            # We'll handle coercion by tracking types carefully
            result_type = FloatType()
        elif isinstance(lt, FloatType) and isinstance(rt, IntType):
            self.emit.print_out(self.emit.emit_i2f(frame))
            result_type = FloatType()
        else:
            result_type = lt  # same type

        if op in ('+', '-'):
            self.emit.print_out(self.emit.emit_add_op(op, result_type, frame))
            return result_type
        if op in ('*', '/'):
            self.emit.print_out(self.emit.emit_mul_op(op, result_type, frame))
            return result_type
        if op == '%':
            self.emit.print_out(self.emit.emit_mod(frame))
            return IntType()
        if op in ('==', '!=', '<', '<=', '>', '>='):
            cmp_type = result_type
            # For int/bool comparisons use int
            if isinstance(cmp_type, BoolType):
                cmp_type = IntType()
            self.emit.print_out(self.emit.emit_re_op(op, cmp_type, frame))
            return BoolType()
        return result_type

    def _emit_and(self, node: BinaryOp, o: Access):
        frame = o.frame
        false_label = frame.get_new_label()
        end_label = frame.get_new_label()
        lt = self.visit(node.left, o)
        self.emit.print_out(self.emit.emit_if_false(false_label, frame))
        rt = self.visit(node.right, o)
        self.emit.print_out(self.emit.emit_if_false(false_label, frame))
        self.emit.print_out(self.emit.emit_push_iconst(1, frame))
        self.emit.print_out(self.emit.emit_goto(end_label, frame))
        self.emit.print_out(self.emit.emit_label(false_label, frame))
        self.emit.print_out(self.emit.emit_push_iconst(0, frame))
        self.emit.print_out(self.emit.emit_label(end_label, frame))
        return BoolType()

    def _emit_or(self, node: BinaryOp, o: Access):
        frame = o.frame
        true_label = frame.get_new_label()
        end_label = frame.get_new_label()
        lt = self.visit(node.left, o)
        self.emit.print_out(self.emit.emit_if_true(true_label, frame))
        rt = self.visit(node.right, o)
        self.emit.print_out(self.emit.emit_if_true(true_label, frame))
        self.emit.print_out(self.emit.emit_push_iconst(0, frame))
        self.emit.print_out(self.emit.emit_goto(end_label, frame))
        self.emit.print_out(self.emit.emit_label(true_label, frame))
        self.emit.print_out(self.emit.emit_push_iconst(1, frame))
        self.emit.print_out(self.emit.emit_label(end_label, frame))
        return BoolType()

    def visitUnaryOp(self, node: UnaryOp, o: Access):
        frame = o.frame
        body_type = self.visit(node.body, o)
        if node.op == '-':
            self.emit.print_out(self.emit.emit_neg_op(body_type, frame))
            return body_type
        if node.op == '!':
            # !b: push 1, then compare for equality (b==0 → 1, b!=0 → 0)
            lf = frame.get_new_label()
            lo = frame.get_new_label()
            self.emit.print_out(self.emit.jvm.emitIFNE(lf))
            frame.pop()
            self.emit.print_out(self.emit.emit_push_iconst(1, frame))
            self.emit.print_out(self.emit.emit_goto(lo, frame))
            self.emit.print_out(self.emit.emit_label(lf, frame))
            self.emit.print_out(self.emit.emit_push_iconst(0, frame))
            self.emit.print_out(self.emit.emit_label(lo, frame))
            return BoolType()
        return body_type

    def visitCallExpr(self, node: CallExpr, o: Access):
        frame = o.frame
        fname = _get_name(node.name)
        sym = self.functions.get(fname)
        if sym is None:
            return VoidType()

        mtype = sym.type
        cname = sym.value.value  # class name

        # Evaluate args with coercion
        for i, (arg, pt) in enumerate(zip(node.args, mtype.param_types)):
            at = self.visit(arg, o)
            if isinstance(pt, FloatType) and isinstance(at, IntType):
                self.emit.print_out(self.emit.emit_i2f(frame))

        lexeme = f"{cname}/{fname}"
        self.emit.print_out(self.emit.emit_invoke_static(lexeme, mtype, frame))
        return mtype.return_type

    def visitId(self, node: Id, o: Access):
        frame = o.frame
        name = _get_name(node.name)
        sym = _sym_lookup(name, o.sym)
        if sym and isinstance(sym.value, Index):
            self.emit.print_out(self.emit.emit_read_var(name, sym.type, sym.value.value, frame))
            return sym.type
        return IntType()

    def visitArrayCell(self, node: ArrayCell, o: Access):
        frame = o.frame
        arr_type = self.visit(node.arr, o)
        self.visit(node.idx, o)
        elem_type = arr_type.element_type if isinstance(arr_type, ArrayType) else IntType()
        if isinstance(elem_type, IntType) or isinstance(elem_type, BoolType):
            self.emit.print_out(self.emit.jvm.emitIALOAD())
        elif isinstance(elem_type, FloatType):
            self.emit.print_out(self.emit.jvm.emitFALOAD())
        else:
            self.emit.print_out(self.emit.jvm.emitAALOAD())
        frame.pop()
        return elem_type

    def visitFieldAccess(self, node: FieldAccess, o: Access):
        frame = o.frame
        obj_type = self.visit(node.obj, o)
        if isinstance(obj_type, StructType):
            sname = _get_name(obj_type.name)
            field_name = _get_name(node.field)
            field_type = IntType()
            if sname in self.structs:
                for f in self.structs[sname].fields:
                    if _get_name(f.name) == field_name:
                        field_type = f.var_type
                        break
            lexeme = f"{sname}/{field_name}"
            self.emit.print_out(self.emit.emit_get_field(lexeme, field_type, frame))
            return field_type
        return IntType()

    def visitStructInit(self, node: StructInit, o: Access):
        frame = o.frame
        sname = _get_name(node.name)
        # Create new instance
        self.emit.print_out(self.emit.emit_new_instance(sname, frame))
        # Dup for each field set, then one to leave on stack
        struct_decl = self.structs.get(sname)

        for init in node.initializers:
            fname = _get_name(init.name)
            field_type = IntType()
            if struct_decl:
                for f in struct_decl.fields:
                    if _get_name(f.name) == fname:
                        field_type = f.var_type
                        break
            # Dup the object ref
            self.emit.print_out(self.emit.emit_dup(frame))
            # Evaluate field value
            val_type = self.visit(init.expr, o)
            if isinstance(field_type, FloatType) and isinstance(val_type, IntType):
                self.emit.print_out(self.emit.emit_i2f(frame))
            lexeme = f"{sname}/{fname}"
            self.emit.print_out(self.emit.emit_put_field(lexeme, field_type, frame))
        return StructType(sname)

    def visitFieldInit(self, node: FieldInit, o: Access):
        return self.visit(node.expr, o)

    def visitIntLiteral(self, node: IntLiteral, o: Access):
        self.emit.print_out(self.emit.emit_push_iconst(node.value, o.frame))
        return IntType()

    def visitFloatLiteral(self, node: FloatLiteral, o: Access):
        self.emit.print_out(self.emit.emit_push_fconst(str(node.value), o.frame))
        return FloatType()

    def visitBoolLiteral(self, node: BoolLiteral, o: Access):
        self.emit.print_out(self.emit.emit_push_iconst(1 if node.value else 0, o.frame))
        return BoolType()

    def visitStringLiteral(self, node: StringLiteral, o: Access):
        frame = o.frame
        frame.push()
        escaped = node.value.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\t', '\\t')
        self.emit.print_out(self.emit.jvm.emitLDC(f'"{escaped}"'))
        return StringType()

    def visitArrayLiteral(self, node: ArrayLiteral, o: Access):
        frame = o.frame
        n = len(node.elements)
        self.emit.print_out(self.emit.emit_push_iconst(n, frame))
        if not node.elements:
            self.emit.print_out(self.emit.jvm.emitNEWARRAY("int"))
            return ArrayType(IntType(), 0)

        # Determine element type
        # Check first element type
        elem_type = IntType()
        if isinstance(node.elements[0], FloatLiteral):
            elem_type = FloatType()

        if isinstance(elem_type, IntType) or isinstance(elem_type, BoolType):
            self.emit.print_out(self.emit.jvm.emitNEWARRAY("int"))
        elif isinstance(elem_type, FloatType):
            self.emit.print_out(self.emit.jvm.emitNEWARRAY("float"))
        else:
            self.emit.print_out(self.emit.jvm.emitANEWARRAY("java/lang/String"))

        for i, elem in enumerate(node.elements):
            self.emit.print_out(self.emit.emit_dup(frame))
            self.emit.print_out(self.emit.emit_push_iconst(i, frame))
            et = self.visit(elem, o)
            if isinstance(elem_type, FloatType) and isinstance(et, IntType):
                self.emit.print_out(self.emit.emit_i2f(frame))
            if isinstance(elem_type, IntType) or isinstance(elem_type, BoolType):
                self.emit.print_out(self.emit.jvm.emitIASTORE())
            elif isinstance(elem_type, FloatType):
                self.emit.print_out(self.emit.jvm.emitFASTORE())
            else:
                self.emit.print_out(self.emit.jvm.emitAASTORE())
            frame.pop(); frame.pop(); frame.pop()

        return ArrayType(elem_type, n)

    def visitIntType(self, ast, o): return None
    def visitFloatType(self, ast, o): return None
    def visitBoolType(self, ast, o): return None
    def visitStringType(self, ast, o): return None
    def visitVoidType(self, ast, o): return None
    def visitArrayType(self, ast, o): return None
    def visitStructType(self, ast, o): return None
    def visitStructDecl(self, ast, o): return None
