import os

#MAX_CHARS = 10000

def get_file_content(working_directory, file_path):
    MAX_CHARS = os.environ.get("MAX_CHARS")
    full_path = os.path.abspath(os.path.join(working_directory, file_path))
    print(f'{full_path}')
    abs_working_directory = os.path.abspath(working_directory)
    print(f'{abs_working_directory}')
    if not(full_path.startswith(abs_working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    elif not(os.path.isfile(full_path)):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:

        with open(full_path, "r") as f:
            return f.read(MAX_CHARS)
    except Exception as e:
        return f'Error: {e}'
