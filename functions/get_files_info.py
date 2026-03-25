import os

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

   
    """
    Get information about files in a directory.

    Args:
        working_directory (str): The base directory to search for files.
        directory (str): The subdirectory to search within the working directory.

    Returns:
        list: A list of dictionaries containing file information.

    import os

    target_directory = os.path.join(working_directory, directory)
    if not os.path.exists(target_directory):
        raise FileNotFoundError(f"Directory '{target_directory}' does not exist.")

    files_info = []
    for root, _, files in os.walk(target_directory):
        for file in files:
            file_path = os.path.join(root, file)
            file_info = {
                "name": file,
                "path": file_path,
                "size": os.path.getsize(file_path),
                "last_modified": os.path.getmtime(file_path),
            }
            files_info.append(file_info)

    return files_info
"""