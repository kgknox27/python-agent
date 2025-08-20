from pathlib import Path

from google.genai.models import types


def get_files_info(working_directory: str, directory: str = ".") -> str:
    full_relative_path: Path = Path(working_directory, directory).resolve()
    working_relative_path: Path = Path(working_directory).resolve()

    if not full_relative_path.is_relative_to(working_relative_path):
        return f"Error: Cannot list '{directory}' as it is outside the permitted working directory"

    if not full_relative_path.is_dir():
        return f"Error: '{directory}' is not a directory"

    try:
        info_list: list[str] = []
        files: list[Path] = list(full_relative_path.iterdir())

        for file in files:
            is_dir: bool = file.is_dir()
            file_info: str = (
                f"- {file.name}: file_size={file.stat().st_size}, is_dir={is_dir}"
            )
            info_list.append(file_info)

        files_info: str = "\n".join(info_list)
        return files_info

    except Exception as e:
        return f"Error listing files: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
