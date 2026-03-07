from functions.get_files_info import get_files_info


def test():
    test_directories = [".", "pkg", "/bin", "../", "main.py"]
    dir_name = "current"
    for dir in test_directories:
        if dir != ".":
            dir_name = dir
        print(f"Result for {dir_name} directory:")
        print(get_files_info("calculator", dir))
        print("----------------------------------")
        print("")


if __name__ == "__main__":
    test()
