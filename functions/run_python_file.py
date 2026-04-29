import os
import subprocess
from google.genai import types

# Function declaration schema

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs specified python file and provides STDOUT and STDERR output where applicable, relative to th working directory. With additional arguments, if needed",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
                "args": types.Schema(
                type=types.Type.ARRAY, # Changed from OBJECT
                description="List of additional arguments to pass to the script",
                items=types.Schema(
                    type=types.Type.STRING # Defines the type of items inside the array
                )
            )
        },
        required=["file_path"]
    ),
)

def run_python_file(working_directory, file_path, args=None):
    abspath = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(abspath, file_path))
    # Will be True or False
    valid_target_file = os.path.commonpath([abspath, target_file]) == abspath
    if not valid_target_file:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    # all checks have passed, now let's run this sucker

    command = ["python", target_file]
    results = []
    if args:
        command.extend(args)
    try:
        completed_proc = subprocess.run(command, capture_output=True, text=True, timeout=30)
        if completed_proc.returncode != 0:
            results.append(f"Process exited with code {completed_proc.returncode}")
        if not completed_proc.stdout and not completed_proc.stderr:
            results.append("No output produced")
        results.append(f"STDOUT: {completed_proc.stdout}")
        results.append(f"STDERR: {completed_proc.stderr}")
        return "\n".join(x for x in results)
    except Exception as e:
        return f"Error: executing Python file: {e}"

