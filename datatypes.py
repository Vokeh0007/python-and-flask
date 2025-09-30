"""
11 --int
21.213 --float
"hello coder" -- string
'c' -- char
True/False -- boolean
the type() function is used to know the datatype of a variable.

"""
type(11)
type(21.213)
type("hello coder")

#changing expression type
a = 5
print(type(a))
a = float(a)
print(type(a))
a = str(a)
print(type(a))
a = bool(a)
print(type(a))

print(type(-2))

print(float(2))

print(int(2.3)) #When we convert an integer into a float, we don't really change the value (i.e., the significand) of the number. However, if we cast a float into an integer, we could potentially lose some information. For example, if we cast the float 1.1 to integer we will get 1 and lose the decimal information (i.e., 0.1):

print(float("1.3"))
#print(int('1 or 2 people'))

print(type(True))

print(int(True))
print(int(False))

print((13//2))

print(type('Hello, world!'))
print(type("hello" == "world"))

"""
Complex Numbers in Python
What are Complex Numbers?
Complex numbers have two parts: a real part and an imaginary part.
written as a + bj where a is the real part and b is the imaginary part.
e.g., 3 + 4j, where 3 is the real part and 4 is the imaginary part.

"""
z = 3 + 4j
print(type(z))