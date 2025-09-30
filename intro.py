print("hello, python!")
# print is a function, hello, python is a string passed as an argument to the function.
#python comments -- using hash(#) symbol for single line comments and """ """ for multi line comments.
"""
errors in python and their types
1. SyntaxError -- occurs when the syntax of the code is incorrect.eg print("hello, python!)
2. IndentationError -- occurs when there is an error in the indentation of the code.eg 
def func():
print("hello")
3. TypeError -- occurs when an operation is performed on a value of inappropriate type.eg 
a = 5
b = "hello"
print(a + b)
4. NameError -- occurs when a variable is not defined.eg 
print(x)
5. ValueError -- occurs when a function receives an argument of correct type but inappropriate value.eg 
int("hello")
6. IndexError -- occurs when trying to access an index that is out of range.eg 
arr = [1, 2, 3]
print(arr[5])
....
"""

""""
Python is what is called an interpreted language. Compiled languages examine your entire program at compile time, and are able to warn you about a whole class of errors prior to execution. In contrast, Python interprets your script line by line as it executes it. Python will stop executing the entire program when it encounters an error (unless the error is expected and handled by the programmer, a more advanced subject that we'll cover later on in this course).
"""
# Print string and error to see the running order

print("This will be printed")
frint("This will cause an error")
print("This will NOT be printed")