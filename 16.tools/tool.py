
#%+%
# step-1
from langchain_core.tools import tool 
def multiply(a, b):
    """
    Multiplies two numbers.
    """
    return a * b

# step-2    add type hints 
def multiply(a:int,b:int)->int:
    """multiply of two number"""
    return a*b

# step 3 add tool decorator 
@tool
def multiply(a:int,b:int)->int:
    '''multiplyof two number'''
    return a*b

result = multiply.invoke({'a':3,'b':4})
print(result)
print(multiply.name)
print(multiply.description)
print(multiply.args)

# decorator 1
# structure custom tools 2
# using base tool class 3
# tools kit 

