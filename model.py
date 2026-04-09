import math
import numpy as np

class MathLogic:
    def __init__(self):
        # We define a safe environment for evaluation
        # to prevent arbitrary code execution while allowing complex math capabilities.
        self.safe_env = {
            'sin': np.sin,
            'cos': np.cos,
            'tan': np.tan,
            'arcsin': np.arcsin,
            'arccos': np.arccos,
            'arctan': np.arctan,
            'log': np.log10, # Log base 10
            'ln': np.log,    # Natural log
            'sqrt': np.sqrt,
            'exp': np.exp,
            'pi': np.pi,
            'e': np.e,
            'abs': abs
        }

    def evaluate_expression(self, expression: str) -> str:
        """
        Evaluates a mathematical expression safely using Python's eval
        restricted to specific math and numpy functions.
        """
        try:
            # Replace common symbols with python operators, e.g. ^ to **
            sanitized_expr = expression.replace('^', '**')
            sanitized_expr = sanitized_expr.replace('÷', '/')
            sanitized_expr = sanitized_expr.replace('×', '*')

            # Don't evaluate empty strings
            if not sanitized_expr.strip():
                return ""

            # Execute evaluation
            result = eval(sanitized_expr, {"__builtins__": None}, self.safe_env)
            
            # Format output to avoid e.g. 2.0 instead of 2 for integers
            # Handling numpy arrays (if somehow evaluated, though mostly singular values expected)
            if isinstance(result, np.ndarray):
                result = result.item()
                
            if isinstance(result, (float, np.floating)):
                if np.isnan(result):
                    return "Math Error"
                if np.isinf(result):
                    return "Overflow Error"
                if int(result) == result:
                    return str(int(result))
                # Round to avoid floating point errors like 0.1+0.2=0.30000000000000004
                return str(round(float(result), 10))
            
            return str(result)

        except ZeroDivisionError:
            return "Error: Division by Zero"
        except ValueError:
            return "Math Error"
        except OverflowError:
            return "Overflow Error"
        except TypeError:
            return "Syntax Error"
        except SyntaxError:
            return "Syntax Error"
        except Exception:
            # Catch all for unexpected evaluation errors
            return "Error"
