from pathlib import Path

from google.genai.models import types

from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    full_relative_path: Path = Path(working_directory, file_path).resolve()
    working_relative_path: Path = Path(working_directory).resolve()

    if not full_relative_path.is_relative_to(working_relative_path):
        return f"Error: Cannot list '{file_path}' as it is outside the permitted working directory"

    if not full_relative_path.is_file():
        return f"Error: '{file_path}' is not a file"

    try:
        with open(full_relative_path, "r", encoding="utf-8") as f:
            file_content_str: str = f.read(MAX_CHARS)
            if len(file_content_str) == MAX_CHARS:
                file_content_str = (
                    file_content_str
                    + '...File "{file_path}" truncated at 10000 characters'
                )
            return file_content_str
    except Exception as e:
        return f"Error listing file content: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of the files specified in file_path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)
