import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    file_name = abs_file_path.split("/").pop()
    if not file_name.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        args_list = ['python3',file_path]
        if len(args_list) > 0:
            for i in args:
                args_list.append(i)
        print(f'Argument {args_list}')        
        completed_process = subprocess.run(args = args_list,cwd=working_directory,timeout=30,capture_output=True)
        if completed_process.returncode == 0 and len(completed_process.stdout) == 0 and len(completed_process.stderr) == 0:
            return "No output produced"
        else:    
            output = f'STDOUT: {completed_process.stdout.decode('utf-8')} STDERR: {completed_process.stderr.decode('utf-8')}' 
            if completed_process.returncode != 0: 
                output += f'Process exited with code {completed_process.returncode}'
            return output
    except Exception as e:
        return f"Error: executing Python file: {e}"



schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path":  types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ), 
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
    ),
)