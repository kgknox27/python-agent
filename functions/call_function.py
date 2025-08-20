from typing import Any, Callable

from google.genai import types
from google.genai.types import Content, FunctionCall

from config import WORKING_DIR
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file


def call_function(function_call_part: FunctionCall, verbose: bool = False) -> Content:
    func_name: str | None = function_call_part.name
    func_args: dict[str, str] | None = function_call_part.args

    assert func_name is not None

    if verbose:
        print(f"Calling function: {func_name}({func_args})")

    print(f" - Calling function: {func_name}")

    function_map: dict[str, Callable[..., Any]] = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    (func_args := func_args or {})["working_directory"] = WORKING_DIR

    if func_name in function_map:
        result: str = function_map[func_name](**func_args)

        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=func_name,
                    response={"result": result},
                )
            ],
        )
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=func_name,
                    response={"error": f"Unknown function: {func_name}"},
                )
            ],
        )
