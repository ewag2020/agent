import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        abs_path = os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(abs_path, directory))

        # Will be True or False
        valid_target_dir = os.path.commonpath([abs_path, target_directory]) == abs_path
        if not valid_target_dir:
            return f"Error: Cannot list {directory} as it is outside the permitted working directory"
        
        if not os.path.isdir(target_directory):
            return f"Error: {directory} is not a directory"

        print(f"Listing files in directory: {target_directory}")
        dir_members = os.listdir(target_directory)
        dir_members_info = ""
        for item in dir_members:
            item_path = os.path.join(target_directory, item)
            item_info = f"{item}: file_size= {os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}"
            dir_members_info += item_info + "\n"

        return dir_members_info
    except Exception as e:
        return f"Error: {str(e)}"
    
schema_get_files_info = types.FunctionDeclaration(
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
