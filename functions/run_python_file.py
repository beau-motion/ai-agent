import os
import subprocess
from google.genai import types


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs the specified python file with any arguments specified",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file name relative to the working_directory to run (include .py)",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Optional argument to pass to the specified python file to run",
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        file_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, file_dir]) == working_dir_abs
        )
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", file_dir]
        if args is not None:
            command.extend(args)

        process = subprocess.run(
            command, cwd=working_dir_abs, capture_output=True, text=True, timeout=3
        )
        output = ""
        if process.returncode != 0:
            output += f"Process exited with code {process}"
        if not process.stdout and not process.stderr:
            output += "\n No output produced"
        if process.stdout:
            output += f"\n STDOUT: {process.stdout}"
        if process.stderr:
            output += f"\n STDERR: {process.stderr}"

        return f"{output}"

    except Exception as e:
        return f"Error executing Python file: {e}"
