import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_directory_abs = os.path.abspath(working_directory)
        file_path_abs = os.path.normpath(os.path.join(working_directory_abs, file_path))
        if os.path.commonpath([working_directory_abs, file_path_abs]) != working_directory_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_path_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path_abs.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", file_path_abs]
        if args:
            command.extend(args)
        output = subprocess.run(command, cwd=working_directory_abs, capture_output=True, text=True, timeout=30)
        output_lines = []
        if output.returncode != 0:
            output_lines.append(f"Process exited with code {output.returncode}")
        if not output.stdout.strip() and not output.stderr.strip():
            output_lines.append("No output produced")
        else:
            output_lines.append(f"STDOUT:\n{output.stdout}")
            output_lines.append(f"STDERR:\n{output.stderr}")
        return "\n".join(output_lines)
    except Exception as e:
        return f"Error: executing Python file: {e}"
