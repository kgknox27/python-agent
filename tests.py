# tests.py

import unittest

from functions.run_python_file import run_python_file
from functions.write_file import write_file
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info


class TestGetFilesInfo(unittest.TestCase):
    @unittest.skip("")
    def test_get_files_info(self) -> None:
        calc_test: str = get_files_info("calculator", ".")
        # print(calc_test)

        calc_test: str = get_files_info("calculator", "pkg")
        print(calc_test)

        calc_test: str = get_files_info("calculator", "/bin")
        print(calc_test)

        calc_test: str = get_files_info("calculator", "../")
        print(calc_test)

    @unittest.skip("")
    def test_get_files_content(self) -> None:
        content_test: str = get_file_content("calculator", "lorem.txt")
        print(content_test[-100:])

        content_test: str = get_file_content("calculator", "main.py")
        print(content_test)

        content_test: str = get_file_content("calculator", "pkg/calculator.py")
        print(content_test)

        content_test: str = get_file_content("calculator", "bin/cat")
        print(content_test)

        content_test: str = get_file_content("calculator", "pkg/doesnotexits.py")
        print(content_test)

    @unittest.skip("")
    def test_write_files(self) -> None:
        write_test: str = write_file(
            "calculator", "lorem.txt", "wait, this isn't lorem ipsum"
        )
        print(write_test)

        write_test: str = write_file(
            "calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"
        )
        print(write_test)

        write_test: str = write_file(
            "calculator", "/tmp/temp.txt", "this should not be allowed"
        )
        print(write_test)

    def test_execute_py(self) -> None:
        py_test = run_python_file("calculator", "main.py", None)
        print(py_test)

        py_test = run_python_file("calculator", "main.py", ["3 + 5"])
        print(py_test)

        py_test = run_python_file("calculator", "tests.py", None)
        print(py_test)

        py_test = run_python_file("calculator", "../main.py", None)
        print(py_test)

        py_test = run_python_file("calculator", "nonexistent.py", None)
        print(py_test)


if __name__ == "__main__":
    _ = unittest.main()
