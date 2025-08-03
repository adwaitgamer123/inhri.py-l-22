class person:
    def __init__(self,name,age,gender):
        self.name = name  
        self.age = age
        self.gender = gender
    def printdetails(self):
        print("name = ",self.name)
        print("age = ",self.age)   
        print("gender = ",self.gender)
class student(person):
    def __init__(self, name, age, gender,grade,school):
        self.grade = grade 
        self.school = school 
        super().__init__(name,age,gender)
adwait = student("Adwait Anoop Nair",13,"Male",8,"Al Yasim International School")
adwait.printdetails()        




