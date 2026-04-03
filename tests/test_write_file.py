from functions.write_file import write_file


def test():
    print("Result for lorem.txt write:")
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print("----------------------------------")
    print("")
    print("Result for pkg/morelorem.txt write:")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print("----------------------------------")
    print("")
    print("Result for /tmp/temp.txt write:")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
    print("----------------------------------")
    print("")


if __name__ == "__main__":
    test()
