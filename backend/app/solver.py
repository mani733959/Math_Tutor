import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

_transformations = standard_transformations + (implicit_multiplication_application,)


def solve_expression(expr: str):
    try:
        expr = expr.replace('^', '**').strip()

        if '=' in expr:
            left, right = expr.split('=', 1)
            left_expr = parse_expr(left, transformations=_transformations)
            right_expr = parse_expr(right, transformations=_transformations)
            equation = sp.Eq(left_expr, right_expr)
            symbols = equation.free_symbols

            if not symbols:
                return str(sp.simplify(left_expr - right_expr))

            solutions = sp.solve(equation, list(symbols), dict=True)
            if not solutions:
                return 'No solution found'
            return str(solutions)

        parsed = parse_expr(expr, transformations=_transformations)
        simplified = sp.simplify(parsed)
        return str(simplified)
    except Exception as e:
        return f"Error: {str(e)}"