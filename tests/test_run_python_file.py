from functions.run_python_file import run_python_file


def test():
    test_files = [
        ["main.py"],
        ["main.py", ["3 + 5"]],
        ["tests.py"],
        ["../main.py"],
        ["nonexistent.py"],
        ["lorem.txt"],
    ]
    for py in test_files:
        print(f'Result for "{py[0]}" Python script:')
        print(run_python_file("calculator", *py))
        print("----------------------------------")
        print("")


if __name__ == "__main__":
    test()
