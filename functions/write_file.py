import os

def write_file(working_directory, file_path, content):
    abspath = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(abspath, file_path))
    # Will be True or False
    valid_target_file = os.path.commonpath([abspath, target_file]) == abspath
    if not valid_target_file:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    try:
        os.makedirs(abspath, exist_ok=True)
        with open(target_file, mode='w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
