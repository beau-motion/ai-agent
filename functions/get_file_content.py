import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="retrieves the content of the specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The desired file name relative to the working_directory to retrieve content from",
            ),
        },
    ),
)


def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        file_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_file_path = (
            os.path.commonpath([working_dir_abs, file_dir]) == working_dir_abs
        )
        if not valid_file_path:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(file_dir, "r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_dir}" truncated at {MAX_CHARS} characters]'

        return content

    except Exception as e:
        print(f"Error: {e}")
