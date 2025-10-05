import os
import functions.config as conf

def get_file_content(working_directory, file_path):
    
    base_path = os.path.normpath(os.path.join(os.path.dirname(__file__), "../"))
    path = os.path.join(working_directory, file_path)
    abs_file_path = os.path.abspath(path)

    if not abs_file_path.startswith(os.path.join(base_path, working_directory)):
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