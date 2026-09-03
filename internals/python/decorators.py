import cProfile
import io
import pstats

from line_profiler import LineProfiler


def decorator_example(func):
    def wrapper():
        print("Before function call")
        func()
        print("After function call")

    return wrapper


def cprofile_decorator(func):
    def wrapper(*args, **kwargs):
        cprofiler = cProfile.Profile()
        cprofiler.enable()

        try:
            func(*args, **kwargs)
        finally:
            cprofiler.disable()

            stream = io.StringIO()
            stats = pstats.Stats(cprofiler, stream=stream)
            stats.sort_stats("cumulative")
            stats.print_stats()

            print(stream.getvalue())

    return wrapper


def line_profiler_decorator(func):
    def wrapper():
        profiler = LineProfiler()
        profiler.add_function(func)
        profiler.enable_by_count()
        func()
        profiler.disable_by_count()
        profiler.print_stats()

    return wrapper


@line_profiler_decorator
def geek():
    print("Hello geeks!")


@cprofile_decorator
def main():
    geek()


if __name__ == "__main__":
    main()
