import os

def write_file(working_directory, file_path, content):

    base_path = os.path.normpath(os.path.join(os.path.dirname(__file__), "../"))
    path = os.path.join(working_directory, file_path)
    abs_file_path = os.path.abspath(path)
    dirpath = os.path.dirname(abs_file_path)

    if not abs_file_path.startswith(os.path.join(base_path, working_directory)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(dirpath):
        os.makedirs(dirpath)
    
    try:
        with open(abs_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return(f"Error: {e}")
