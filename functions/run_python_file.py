import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_path = os.path.abspath(os.path.join(abs_working_dir, file_path))

        if not target_path.startswith(abs_working_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python3", file_path]
        if args:
            command.extend(args)

        output = subprocess.run(
            command, cwd=abs_working_dir, timeout=30, capture_output=True, check=False, text=True
        )

        result = f"""
        STDOUT: {output.stdout}
        STDERR: {output.stderr}
        """

        if output.stdout == "" and output.stderr == "":
            result += "No output produced"

        if output.returncode != 0:
            result += f"Process exited with code X {output.returncode}"

        return result

    except Exception as e:
        return f"Error: executing Python file: {e}"
