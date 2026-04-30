class Student:
    _SchoolName = 'XYZ School'

    def __init__(self, name, age):
        self.name = name

    def _Display(self):
        print("This is a private method")

std = Student("Bill", 15)
print(std._SchoolName)