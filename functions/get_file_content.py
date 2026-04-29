import os
from config import MAX_CHARS
from google.genai import types

# Function declaration schema

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads specified file in a specified directory relative to the working directory, up to a specified character length",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read the contents of, relative to the working directory",
            ),
        },
        required=["file_path"]
    ),
)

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
