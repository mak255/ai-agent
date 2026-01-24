import os
from google.genai import types


def get_files_info(working_directory: str, directory="."):
    working_directory_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_directory_abs, directory))

    if working_directory_abs != os.path.commonpath([working_directory_abs, target_dir]):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if os.path.isfile(target_dir):
        return f'Error: "{directory}" is not a directory'

    return "\n".join(
        map(
            lambda listing: f"- {listing}: file_size={os.path.getsize(os.path.join(target_dir, listing))} bytes is_dir={os.path.isdir(os.path.join(target_dir, listing))}",
            os.listdir(target_dir),
        )
    )


schema_get_file_info = types.FunctionDeclaration(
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
    ),
)
