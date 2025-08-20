from pathlib import Path
import subprocess

from google.genai.models import types


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    if args is None:
        args = []

    full_relative_path: Path = Path(working_directory, file_path).resolve()
    working_relative_path: Path = Path(working_directory).resolve()

    if not full_relative_path.is_relative_to(working_relative_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not full_relative_path.is_file():
        return f'Error: File "{file_path}" not found.'

    if not full_relative_path.suffix == ".py":
        return f"Error: '{full_relative_path}' is not a Python file."

    try:
        new_args = ["python3", str(full_relative_path)] + args
        result: subprocess.CompletedProcess[str] = subprocess.run(
            args=new_args,
            capture_output=True,
            timeout=30,
            text=True,
        )
        run_stout: str = result.stdout if result.stdout else "No output produced"
        run_sterr: str = result.stderr
        return_code: int = result.returncode

        err_text: str = (
            "" if return_code == 0 else f"Process exited with code: {return_code}"
        )

        return f"STDOUT: {run_stout}\n STDERR: {run_sterr}\n {err_text}"

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the file specified in the file path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional array of string arguments that can be passed into the file to execute",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional argument that can be passed",
                ),
            ),
        },
        required=["file_path"],
    ),
)
