from functions.get_files_info import get_files_info

testcases = [
    ("calculator", "."),
    ("calculator", "pkg"),
    ("calculator", "/bin"),
    ("calculator", "../"),
]

for test in testcases:
    print(get_files_info(*test))
