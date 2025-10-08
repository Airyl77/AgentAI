from ast import arg
import os
import subprocess
import functions.config as conf
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file located within a specified working directory, with optional command-line arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file to read, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING, 
                    default=[], 
                    description="Optional arguments to pass to the Python file.",
                    ),  # Add this line
                description="A list of command-line arguments to pass to the Python script. If none provided, use empty list",
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(working_directory, file_path, args=[]):
    """
    Executes a Python file located within a specified working directory, with optional command-line arguments.
    Args:
        working_directory (str): The directory relative to the project base where the Python file is located.
        file_path (str): The path to the Python file to execute, relative to the working directory.
        args (list, optional): A list of command-line arguments to pass to the Python script. Defaults to an empty list.
    Returns:
        str: The combined standard output and standard error from the executed Python file, or an error message if execution fails
        or is not permitted.
    Notes:
        - The function ensures the file is within the permitted working directory and is a Python file.
        - Execution is limited to 30 seconds.
        - Returns error messages for invalid paths, non-Python files, or execution errors.
    """
    
    base_path = os.path.normpath(os.path.join(os.path.dirname(__file__), "../"))
    path = os.path.join(working_directory, file_path)
    abs_file_path = os.path.abspath(path)
    abs_working_dir = os.path.abspath(os.path.join(base_path, working_directory))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    if os.path.isfile(abs_file_path) and not abs_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        commands = ["python", abs_file_path]
        if args:
            commands.extend(args)
        result = subprocess.run(
            commands,
            capture_output=True,
            text=True,
            timeout=30,
            cwd=abs_working_dir,
        )
        output = []
        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")

        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")

        return "\n".join(output) if output else "No output produced."

    except Exception as e:
        return f"Error: executing Python file: {e}"