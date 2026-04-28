import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    abspath = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(abspath, file_path))
    # Will be True or False
    valid_target_file = os.path.commonpath([abspath, target_file]) == abspath
    if not valid_target_file:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(target_file, mode='r') as f:
            contents = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                contents += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return contents
    except Exception as e:
        return f"Error: {e}"
