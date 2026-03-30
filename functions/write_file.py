import os
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))

        # Will be True or False
        valid_target_dir = os.path.commonpath([abs_path, target_file]) == abs_path
        if not valid_target_dir:
            return f"Error: Cannot write to {target_file} as it is outside the permitted working directory"

        if os.path.isdir(target_file):
            return f"Error: Cannot write to {target_file} as it is a directory"

        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, "w") as file:
            file.write(content)
        
        return f'Successfully wrote to {target_file} ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {str(e)}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file",
            )
        },
        required=["file_path", "content"]
    ),
)
