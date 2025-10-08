# tests.py

# import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

# class TestGetFilesInfo(unittest.TestCase):
#     def test_get_files_info(self):
#         result = get_files_info("calculator", ".")
#         self.assertEqual('- pkg: file_size=4096 bytes, is_dir=True\n- tests.py: file_size=1342 bytes, is_dir=False\n- main.py: file_size=729 bytes, is_dir=False', result)

#     def test_get_files_info2(self):
#         result = get_files_info("calculator", "pkg")
#         self.assertEqual('- pkg: file_size=4096 bytes, is_dir=True\n- tests.py: file_size=1342 bytes, is_dir=False\n- main.py: file_size=729 bytes, is_dir=False', result)

# if __name__ == "__main__":
#     unittest.main(verbosity=2)

# print("Result for current directory:")
# print(get_files_info("calculator", "."))

# print("\nResult for 'pkg' directory:")
# print(get_files_info("calculator", "pkg"))

# print("\nResult for '/bin' directory:")
# print(get_files_info("calculator", "/bin"))

# print("\nResult for '../' directory:")
# print(get_files_info("calculator", "../"))

# print(get_file_content("calculator", "main.py"))
# print(get_file_content("calculator", "pkg/calculator.py"))
# print(get_file_content("calculator", "/bin/cat"))
# print(get_file_content("calculator", "pkg/does_not_exist.py"))


# print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
# print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
# print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

print(run_python_file("calculator", "main.py")) # (should print the calculator's usage instructions)
print(run_python_file("calculator", "main.py", ["3 + 5"])) # (should run the calculator... which gives a kinda nasty rendered result)
print(run_python_file("calculator", "tests.py"))
print(run_python_file("calculator", "../main.py")) # (this should return an error)
print(run_python_file("calculator", "nonexistent.py")) # (this should return an error)