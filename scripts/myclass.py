from .myexception import MyExceptionError


class MyClass:
    def run(self):
        raise MyExceptionError("coucou")

if __name__ == "__main__":
    c = MyClass()
    try:
        c.run()
        print("no exception raised")
    except MyExceptionError:
        print("exception raised !")
