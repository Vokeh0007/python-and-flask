#python is an oop language.
#object instance of a class.
#instantiation -- process of creating an object.

class MyComplexNumber:
    def __init__(self, real =0 , imag = 0):
        print("I am being created")
        self.real_part = real
        self.imag_part = imag

    def displayComplex(self):
        print("{0} + {i}j".format(self.real_part, self.imag_part))