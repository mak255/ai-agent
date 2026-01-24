import os
import subprocess

from google.genai import types


def run_python_file(working_directory: str, file_path: str, args=None):
    working_directory_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))

    if working_directory_abs != os.path.commonpath(
        [working_directory_abs, target_file]
    ):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if target_file.endswith(".py") is False:
        return f'Error: "{file_path}" is not a Python file'

    try:
        command = ["python", target_file]
        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            cwd=working_directory_abs,
            timeout=30,
        )
        if result.returncode != 0:
            return f"Process exited with code {result.returncode}"
        if not result.stdout and not result.stderr:
            return "No output produced"
        return f"STDOUT:{result.stdout}\nSTDERR:{result.stderr}"
    except Exception as e:
        return f'Error: Failed to run file "{file_path}". Reason: {str(e)}'


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file located within the working directory and returns its output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of arguments to pass to the Python script",
            ),
        },
        required=["file_path"],
    ),
)
