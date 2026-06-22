from langchain_core.tools import tool

# Step-1: Create a function

def multipy(a,b):
    """Multiply two numbers"""
    return a*b

# Step-2: add type hints

def multipy(a: int, b: int)->int:
    """Multiply two numbers"""
    return a*b

# Step-3: add tool decorator

@tool
def multipy(a: int, b: int)->int:
    """Multiply two numbers"""
    return a*b

result=multipy.invoke({"a":2, "b":5})
print(result)