from pathlib import Path

from google.genai.models import types


def write_file(working_directory: str, file_path: str, content: str) -> str:
    full_relative_path: Path = Path(working_directory, file_path).resolve()
    working_relative_path: Path = Path(working_directory).resolve()

    if not full_relative_path.is_relative_to(working_relative_path):
        return f"Error: Cannot write '{file_path}' as it is outside the permitted working directory"

    if not full_relative_path.exists():
        try:
            full_relative_path.parent.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            return f"Error: Could not create directories in {full_relative_path}: {e}"

    try:
        with open(full_relative_path, "w", encoding="utf-8") as f:
            _ = f.write(content)
            return f"Successfully wrote to '{full_relative_path}' ({len(content)} characters written)"
    except Exception as e:
        return f"Error writing file {full_relative_path}: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the data specified in the content argument to the file specified in the file_path argument, constrained to the working directory. file_path is relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file as a string",
            ),
        },
        required=["file_path", "content"],
    ),
)
