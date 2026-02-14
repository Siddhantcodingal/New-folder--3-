class IO_string:
    def __init__(self):
        self.str1=""
    def getstring(self):
        self.str1=input("Enter a string:")
    def printstring(self):
        print(f"The result is {self.str1.upper()}")
str1=IO_string()
str1.getstring()
str1.printstring()