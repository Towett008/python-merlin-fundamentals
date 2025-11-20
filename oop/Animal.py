class Animal:
    def __init__(self,name, breed):
        self.name = name
        self.breed = breed

    def speak(self, sound):
        return f"{self.name} says {sound}"
 # Classes are defined using nameofClass() -> class is observing inheritance   
class Lion(Animal): # Sub Classes
    #use the super keyword to add extra attributes that are not part of the inherited scope 
    def __init__(self, name, breed,age):
        super().__init__(name, breed)
        self.age = age 

    def eat(self):
        return f"{self.name} eats Meat!!"
class Cub(Lion):
    def __init__(self, name, breed, age, dob):
        super().__init__(name, breed, age)

        self.dob = dob

class Cat(Animal): # Sub Classes
    def eat(self):
        return f"{self.name} eats Meat and drinks Milk!!"
    ## method overriding -  define  the method the same way but gives  a diffrent action
    def speak(self,sound):
        return f"{self.name} makes a sound: {sound}"
lion = Lion("Simba", "BreedA", 10)
cat = Cat("Moon", "catX")
print(f" {lion.eat()} and makes the sound {lion.speak("Roars")}")
print(lion.speak("roar")) # polymorhism - method overridind - define the method the same way but gives a diffrent action
print (cat.speak("meaows!!"))
## Classes inherit from multiple parent class ; Simply separate with a ,
## Method Resolution order :  simply observes priority to the class on the left
class A:
    def greet(self):
        return "Hello from A"
class B:
    def greet(self):
        return "Hello from B"
class C(A,B):
    pass
object_c = C()
print(object_c.greet())
    

