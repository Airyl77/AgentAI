import os
import functions.config as conf
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a specified file within a permitted working directory, ensuring security checks " \
    "to prevent access outside the allowed directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file to read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)


def get_file_content(working_directory, file_path):
    """
    Reads the content of a specified file within a permitted working directory, ensuring security checks 
    to prevent access outside the allowed directory.
    Args:
        working_directory (str): The base directory relative to which file access is permitted.
        file_path (str): The relative path to the file to be read.
    Returns:
        str: The content of the file if successful. If the file is too large (over 10,000 characters), the content is truncated 
        and a notice is appended.
        Returns an error message string if the file does not exist, is not a regular file, is outside the permitted directory,
        or if an exception occurs during reading.
    """
    
    base_path = os.path.normpath(os.path.join(os.path.dirname(__file__), "../"))
    path = os.path.join(working_directory, file_path)
    abs_file_path = os.path.abspath(path)
    abs_working_dir = os.path.abspath(os.path.join(base_path, working_directory))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(abs_file_path):
        return f'Error: The file "{file_path}" does not exist.'
    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}.'

    try:
        with open(abs_file_path, 'r') as file:
            if (os.path.getsize(abs_file_path) > 10000):
                content = file.read(conf.MAX_CHARS)
                content += f'[...File "{file_path}" truncated at 10000 characters]'
            else:
                content = file.read()
            return content
    except Exception as e:
        return f"Error reading file: {e}"