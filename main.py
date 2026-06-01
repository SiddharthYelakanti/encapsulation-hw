class inputString():
    def __init__(self, str):
        self.str = str
    def rev_str(self):
        print("Reversed string is:  ", self.str[::-1])    

str = input("Enter a string: ")
obj = inputString(str)    
obj.rev_str()

