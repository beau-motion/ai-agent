from functions.get_file_content import get_file_content


def test():
    test_files = ["main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"]
    dir_name = "current"
    for dir in test_files:
        if dir != ".":
            dir_name = dir
        print(f"Result for {dir_name} directory:")
        print(get_file_content("calculator", dir))
        print("----------------------------------")
        print("")


if __name__ == "__main__":
    test()
