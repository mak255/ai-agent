import os
from config import MAX_CHARS

from google.genai import types


def get_file_content(working_directory: str, file_path: str):
    working_directory_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))

    if working_directory_abs != os.path.commonpath(
        [working_directory_abs, target_file]
    ):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    with open(target_file, "r") as f:
        content = f.read(MAX_CHARS)
        if f.read():
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)
