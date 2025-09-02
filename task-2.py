class Student:
    clg_name="JNTUK"
    def __init__(self,id1, name1, age1, branch1,percentage1):
        self.id=id1
        self.name=name1
        self.age=age1
        self.branch=branch1
        self.percentage=percentage1
    def details(self):
        print(self.id,self.name,self.age,self.branch,self.percentage)
    @classmethod
    def change_clg_name(cls,new_clg_name):
        cls.change_clg_name=new_clg_name
    @staticmethod
    def add_information():
        print("student details")
        print()
s1=Student(10,'Ram',20, 'CSE',70)
s2=Student(20,'Raj',21, 'ECE', 74)
s1.branch='AIML'
print(s1.branch)
s2.branch='EEE'
print(s2.branch)
s1.details()
s2.add_information()
s1.change_clg_name("JNTUH")
print(s1.change_clg_name)




