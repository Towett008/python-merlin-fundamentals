class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
class Car:
    def __init__(self,model,horsepower):
        self.model = model
        self.engine = Engine(horsepower=horsepower) #composition
my_car = Car("BMW",300)
print(my_car.engine.horsepower) # Enine live sor dies with car


       