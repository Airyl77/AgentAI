import os
from google.genai import types

BASE_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), "../"))

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)


def get_files_info(working_directory, directory="."):
    result = []
    
    path = os.path.join(working_directory, directory)
    abspath = os.path.abspath(path)
    # print(path, abspath, BASE_PATH)
    if not abspath.startswith(os.path.abspath(os.path.join(BASE_PATH, working_directory))):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.exists(abspath):
        return f'Error: The directory "{directory}" does not exist.'
    if not os.path.isdir(abspath):
        return f'Error: The path "{directory}" is not a directory.'

    try:
        for item in os.listdir(abspath):
            item_path = os.path.join(abspath, item)
            name = os.path.basename(item_path)
            size = 4096
            if os.path.isfile(item_path):
                size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            result.append(f"- {name}: file_size={size} bytes, is_dir={is_dir}")

    except Exception as e:
        print(f"Error: {e}")

    return "\n".join(result)


