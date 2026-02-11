# File: lib/string_builder.py


class StringBuilder:
    def __init__(self):
        self.str = ""

    def add(self, text):
        if len(str(text)) > 100:
            raise ValueError("Text is too long!")
        self.str += str(text)            

    def size(self):
        return len(self.str)

    def output(self):
        return self.str
    
    def clear(self):
        self.str = ""
