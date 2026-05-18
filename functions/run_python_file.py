import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        absolute_file_path =  os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, absolute_file_path]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
        if not os.path.isfile(absolute_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", absolute_file_path]
        if args:    
            command.extend(args)

        result = subprocess.run(
            command,
            cwd = working_directory,
            capture_output=True,
            text=True,
            timeout=30
        )

        output_str = []

        #0 er ligmed succes, alt andet er fejl
        if result.returncode !=0:
            output_str.append(f"Process exited with code {result.returncode}")
        #Tomme str er "falsy", hvorfor der bare kan skrives if uden anden argument
        if not result.stdout and not result.stderr:
            output_str.append(f"No output produced")
        if result.stdout:
            output_str.append(f"STDOUT: {result.stdout}")
        if result.stderr:
            output_str.append(f"STDERR: {result.stderr}")
        
        return "\n".join(output_str)

    except Exception as e:
        return f"Error: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a '.py' file at the specified path, relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to run, relative to the working directory. For example: 'output.py' or 'pkg/result.txt'",
            ),
            "args": types.Schema(
            type=types.Type.ARRAY,
            items=types.Schema(type=types.Type.STRING),
            description="Optional list of arguments to pass to the Python file"
            ),
        },
    ),
)