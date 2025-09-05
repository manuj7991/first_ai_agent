import os

def get_files_info(working_directory, directory="."):
    full_path = os.path.abspath(os.path.join(working_directory, directory))
    abs_working_directory = os.path.abspath(working_directory)
    if not(full_path.startswith(abs_working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    elif not(os.path.isdir(full_path)):
        return f'Error: "{directory}" is not a directory'
    
    try:
        lines = []
        for name in os.listdir(full_path):
            item_path = os.path.join(full_path, name)
            is_dir = os.path.isdir(item_path)
            size = os.path.getsize(item_path)
            lines.append(f'- {name}: file_size={size} bytes, is_dir={is_dir}')
        return "\n".join(lines)
    except Exception as e:
        return f'  Error: {e}'


