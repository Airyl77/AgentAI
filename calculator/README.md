# Calculator

A simple calculator application that evaluates mathematical expressions provided as command-line arguments.

**Features:**

*   Supports addition, subtraction, multiplication, and division.
*   Handles nested and complex expressions.
*   Provides error handling for invalid expressions.
*   Outputs the result in JSON format.

**Usage:**

```bash
python main.py "<expression>"
```

**Example:**

```bash
python main.py "2 * 3 - 8 / 2 + 5"
```

**Output:**

```json
{
  "expression": "2 * 3 - 8 / 2 + 5",
  "result": 7
}
```