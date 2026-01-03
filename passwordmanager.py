# disctionary 
"""student = {
"name": "Alice",
"age": 21,
"grade": "A"
}
print(student)
print(student["name"])
print(student["grade"])
print(student.keys())
print(student.values())
student["age"]=25 
student["name"]="anonomous"
student["grade"]="fail"
print(student)
print(student["age"])
print(student["name"])
print(student["grade"])
print(student.values())
print(student.items())
print(student.clear())
"""
class car:
    model = "Bmw"
    def __init__(self,name,price):
     self.name=name
     self.price = price
    def speed(self):
       print(f"my the speed of  {self.name} is 100km/pr")
       print(f"the name of my car is {self.name} and its price is {self.price}")

mycar = car("tesla",2000)
myfriendcar = car("volvo",150)
mycar.speed()
myfriendcar.speed()
print(mycar.name)