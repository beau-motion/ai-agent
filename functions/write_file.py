import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Creates a file and any necessary parent directory and inputs provided content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The desired file name including any parent folders relative to the working_directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written into the file_path specified",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        full_path = os.path.join(working_dir_abs, file_path)
        full_path = os.path.normpath(full_path)
        print(full_path)
        full_dir = os.path.dirname(full_path)
        print(full_dir)
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, full_path]) == working_dir_abs
        )
        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(full_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(full_dir, exist_ok=True)
        with open(full_path, "w") as f:
            f.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error writing file: {e}"
