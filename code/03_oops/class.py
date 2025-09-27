
class Car:
    def __init__(self, brand, model):
         brand = brand
         self.model = model

    def full_name(self):
       print(f"{self.brand}-{self.model}")  


class ElectricCar (Car):

    def __init__(self, battery_size):
         self.battery_size = battery_size


    def __init__(self, battery_size, brand, model):
         super().__init__(brand, model)
         self.battery_size = battery_size
         
    def full_name(self):
       return (f"{self.brand}-{self.model}-{self.battery_size}")  
   
car1 = Car("tata", "toyota")
car2 = Car("honda", "kiya")

# print(car1.brand)
# print(f"{car2.brand}-{car2.model}")
# car1.full_name()
car3 = ElectricCar("22v", "tata", "toyota")
car4 = ElectricCar("22v")
print(car4.battery_size)
# print(car3.full_name())