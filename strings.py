#indexing of strings
s = "Hello, World!"
print(s[0])
print(s[-3]) # negative indexing -- starts from the end
print(s[1:6]) # slicing

#sequence[start:stop:step]
"""
start: index where slicing starts (inclusive)

stop: index where slicing ends (exclusive)

step: how much the index moves each time; negative for reverse
"""
print(s[-1:-6:-1]) # reverse slicing
print(s[::2]) # step size 
print(s[::-1]) # reverse string  
len(s)
s.lower()
s.upper()
s.strip() # removes whitespace from both ends
s.replace("H", "J")
s.split(",") # returns a list
s.find("W") # returns the index of first occurrence of the substring
s.index("W") # returns the index of first occurrence of the substring
s.count("l") # returns the count of occurrences of the substring
s.startswith("H") # returns True if the string starts with the substring
s.endswith("!") # returns True if the string ends with the substring
s.isalpha() # returns True if all characters in the string are alphabetic
s.isdigit() # returns True if all characters in the string are digits
s.isalnum() # returns True if all characters in the string are alphanumeric
s.capitalize() # capitalizes the first character of the string
s.title() # capitalizes the first character of each word in the string
s.center(50) # centers the string in a field of given width
s.ljust(50) # left justifies the string in a field of given width
s.rjust(50) # right justifies the string in a field of given width
s.zfill(50) # pads the string with zeros on the left to fill the field
s.encode() # encodes the string to bytes
s.format() # formats the string
s.format_map() # formats the string using a mapping
s.join(["Hello", "World"]) # joins the list of strings with the string as separator
s.partition(",") # splits the string into a tuple of three parts
s.rpartition(",") # splits the string into a tuple of three parts from the right
s.splitlines() # splits the string at line breaks
s.swapcase() # swaps the case of the string
s.translate(str.maketrans("H", "J")) # translates the string using a translation table
s.removeprefix("Hello") # removes the prefix from the string
s.removesuffix("!") # removes the suffix from the string
s.islower() # returns True if all characters in the string are lowercase
s.isupper() # returns True if all characters in the string are uppercase
s.isspace() # returns True if all characters in the string are whitespace
s.partition("o") # splits the string into a tuple of three parts
s.rpartition("o") # splits the string into a tuple of three parts from the right
s.split("o") # splits the string at each occurrence of the substring
s.rsplit("o") # splits the string at each occurrence of the substring from the right
s.expandtabs() # expands tabs in the string to spaces
s.encode("utf-8") # encodes the string to bytes using the specified encoding
s.isnumeric() # returns True if all characters in the string are numeric
s.isdecimal() # returns True if all characters in the string are decimal
s.removeprefix("Hello") # removes the prefix from the string
