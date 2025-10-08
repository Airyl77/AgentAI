import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the given content to a file within a specified working directory, ensuring the file path is within the " \
    "permitted directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path (from the working directory) to the file to write.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file.",
            ),
        },
        required=["file_path", "content"],
    ),
)


def write_file(working_directory, file_path, content):
    """
    Writes the given content to a file within a specified working directory, ensuring the file path is within the permitted directory.
    Args:
        working_directory (str): The base directory where files are allowed to be written.
        file_path (str): The relative path (from the working directory) to the file to write.
        content (str): The content to write to the file.
    Returns:
        str: A success message indicating the file was written and the number of characters written,
             or an error message if the operation failed or the file path is outside the permitted directory.
    Notes:
        - If the target directory does not exist, it will be created.
        - The function prevents writing files outside the specified working directory for security.
    """

    base_path = os.path.normpath(os.path.join(os.path.dirname(__file__), "../"))
    path = os.path.join(working_directory, file_path)
    abs_file_path = os.path.abspath(path)
    dirpath = os.path.dirname(abs_file_path)
    abs_working_dir = os.path.abspath(os.path.join(base_path, working_directory))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(dirpath):
        os.makedirs(dirpath)
    
    try:
        with open(abs_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return(f"Error: {e}")
