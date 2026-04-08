class student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
s1 = student("arun",90)
print(s1.name)
print(s1.marks)
s1.name = "madhu"
print(s1.name)