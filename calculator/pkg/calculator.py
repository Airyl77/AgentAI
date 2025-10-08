# calculator.py

class Calculator:
    """
    A simple calculator class that can evaluate infix expressions.
    """
    def __init__(self):
        """
        Initializes the Calculator with supported operators and their precedence.
        """
        self.operators = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
        }
        self.precedence = {
            "+": 1,
            "-": 1,
            "*": 2,
            "/": 2,
        }

    def evaluate(self, expression):
        """
        Evaluates an infix expression.

        Args:
            expression: The infix expression to evaluate (e.g., "3 + 7 * 2").

        Returns:
            The result of the expression as a float.

        Raises:
            ValueError: If the expression is invalid or contains invalid tokens.
        """
        if not expression or expression.isspace():
            return None
        tokens = expression.strip().split()
        return self._evaluate_infix(tokens)

    def _evaluate_infix(self, tokens):
        """
        Helper function to evaluate an infix expression given a list of tokens.

        Args:
            tokens: A list of tokens representing the infix expression.

        Returns:
            The result of the expression as a float.

        Raises:
            ValueError: If the expression is invalid or contains invalid tokens.
        """
        values = []
        operators = []

        for token in tokens:
            if token in self.operators:
                while (
                    operators
                    and operators[-1] in self.operators
                    and self.precedence[operators[-1]] >= self.precedence[token]
                ):
                    self._apply_operator(operators, values)
                operators.append(token)
            else:
                try:
                    values.append(float(token))
                except ValueError:
                    raise ValueError(f"invalid token: {token}")

        while operators:
            self._apply_operator(operators, values)

        if len(values) != 1:
            raise ValueError("invalid expression")

        return values[0]

    def _apply_operator(self, operators, values):
        """
        Helper function to apply an operator to the top two values on the stack.

        Args:
            operators: The stack of operators.
            values: The stack of values.

        Raises:
            ValueError: If there are not enough operands for the operator.
        """
        if not operators:
            return

        operator = operators.pop()
        if len(values) < 2:
            raise ValueError(f"not enough operands for operator {operator}")

        b = values.pop()
        a = values.pop()
        values.append(self.operators[operator](a, b))

if __name__ == "__main__":
    calculator = Calculator()
    result = calculator.evaluate("3 + 7 * 2")
    print(f"Result: {result}")