import os
import subprocess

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

