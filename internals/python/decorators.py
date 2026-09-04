def decorator_example(func):
    def wrapper():
        print("Before function call")
        func()
        print("After function call")

    return wrapper


@decorator_example
def main():
    print("Hello World")


if __name__ == "__main__":
    main()
