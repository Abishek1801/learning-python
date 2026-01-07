# function decorators
'''How They Work (The Flow):

Decorator Definition: You define a function (the decorator) that takes another function as an argument and returns a new function (the wrapper).
Decoration: You use the @decorator_name syntax above the function you want to decorate. This is syntactic sugar for function = decorator_name(function).
Function Call: When you call the decorated function, you're actually calling the wrapper function returned by the decorator.
Wrapper Execution: The wrapper function executes, which may include:
Pre-processing (code before calling the original function).
Calling the original function.
Post-processing (code after calling the original function).
Return Value: The wrapper function returns the result (if any) of the original function.'''

# example 1
'''def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()'''

# example 2
'''import logging

logging.basicConfig(level=logging.INFO)

def log_function_call(func):
    def wrapper(*args, **kwargs):
        logging.info(f"Calling {func.__name__} with args: {args}, kwargs: {kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"{func.__name__} returned: {result}")
        return result
    return wrapper

@log_function_call
def add(x, y):
    return x + y

result = add(5, 3)
print(f"Result: {result}")'''

# example 3
def requires_auth(func):
    def wrapper(*args, **kwargs):
        user_authenticated = True  # Replace with actual auth logic
        if user_authenticated:
            return func(*args, **kwargs)
        else:
            return "Unauthorized"
    return wrapper

@requires_auth
def sensitive_data():
    return "Top secret data!"

print(sensitive_data())


