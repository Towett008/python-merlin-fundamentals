class Driver:
    def __init__(self,name):
       self.name = name

class Car:
    def __init__(self,model):
        self.model = model
    def assign_driver(self, driver):
        # driver refrence an actual object
        self.driver = driver # assosiation
        print(f"{driver.name} is now driving {self.model}")

driver1 = Driver("Cynthia")
driver2  = Driver("Towett")
car1 =  Car("Toyota Corolla")
car1.assign_driver(driver1)