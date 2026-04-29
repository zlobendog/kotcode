import os
from google.genai import types

# Function declaration schema

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes provided content to the specified file, relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write into, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write into the file"
                )
        },
        required=["file_path", "content"]
    ),
)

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
