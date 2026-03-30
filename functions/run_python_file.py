import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
        try:
            abs_path = os.path.abspath(working_directory)
            target_file = os.path.normpath(os.path.join(abs_path, file_path))

            # Will be True or False
            valid_target_dir = os.path.commonpath([abs_path, target_file]) == abs_path
            if not valid_target_dir:
                return f"Error: Cannot execute \"{file_path}\" as it is outside the permitted working directory"

            if not os.path.exists(target_file) or not os.path.isfile(target_file):
                return f"Error: \"{file_path}\" does not exist or is not a regular file"

            if not target_file.endswith(".py"):
                return f"Error: \"{file_path}\" is not a Python file"
            
            #command = ["python", target_file].extend(args or [])
            command = ["python", target_file]
            command.extend(args or [])
            result = subprocess.run(command, capture_output=True, text=True, timeout=30)
            result_string = ""
            if result.returncode != 0:
                result_string += f"Process exited with code {result.returncode}\n"
            if len(result.stdout) == 0 or len(result.stderr) == 0:
                result_string += "No output produced\n"
            result_string += f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}"
            return result_string
        except Exception as e:
            return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file in the specified working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of string arguments to pass to the Python file when executing",
            )
        },
        required=["file_path"]
    ),
)


