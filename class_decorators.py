'''How They Work (The Flow):

Decorator Definition:
A class decorator can be a function or a class itself.
If it's a function, it takes a class as input and returns a modified class.
If it's a class, it typically implements the __call__ method, which allows it to be called like a function.
Decoration: You use the @decorator_name syntax above the class you want to decorate. This is syntactic sugar for Class = decorator_name(Class).
Class Instantiation: When you create an instance of the decorated class, the decorator's logic is executed.
Modified Behavior: The decorator can:
Add new attributes or methods to the class.
Modify existing attributes or methods.
Intercept and modify instance creation.
Wrap the class's methods with additional logic'''

# class decorators  
'''class CountCalls:
    def __init__(self, func):
        self.func = func
        self.call_count = 0

    def __call__(self, *args, **kwargs):
        self.call_count += 1
        print(f"Call {self.call_count} of {self.func.__name__}")
        return self.func(*args, **kwargs)

@CountCalls
def say_hi():
    print("Hi!")

say_hi()
say_hi()'''

'''def add_method(cls):
    def new_method(self):
        return "New method added by decorator"
    cls.new_method = new_method
    return cls

@add_method
class MyClass:
    print("MyClass")

obj = MyClass()
print(obj.new_method())'''

class InitLogger:
    def __init__(self, cls):
        self.cls = cls

    def __call__(self, *args, **kwargs):
        print(f"Creating instance of {self.cls.__name__}")
        instance = self.cls(*args, **kwargs)
        print(f"Instance of {self.cls.__name__} created")
        return instance

@InitLogger
class MyData:
    def __init__(self, value):
        self.value = value

data = MyData(10)
print(data.value)