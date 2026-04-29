import os
from google.genai import types

# Function declaration schema

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["directory"]
    ),
)

def get_files_info(working_directory, directory="."):
    abspath = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abspath, directory))
    # Will be True or False
    valid_target_dir = os.path.commonpath([abspath, target_dir]) == abspath
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    try:
        result = []
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            current_item = f" - {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}"
            result.append(current_item)
    except Exception as e:
        return f"Error: {e}"

    return "\n".join(x for x in result)
