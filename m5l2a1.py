class IOString:

    def __init__(self):
        self.str1 = ""

    def get_name_string(self):
        self.str1 = input("enter your name :")
        print("welcome", self.str1)

    def display_name_in_uc(self):
        print("your name in uppercase is :", self.str1.upper())

sub = IOString()

sub.get_name_string()
sub.display_name_in_uc()


