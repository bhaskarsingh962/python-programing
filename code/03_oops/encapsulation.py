
class Car:
    def __init__(self, __brand, __model):
         self.__brand = __brand
         self.__model = __model

    def full_name(self):
       print(f"{self.brand}-{self.model}")  
    
    def get_Brand(self):
       return self.__brand 
    
    @property
    def get_model(self):
       return self.__model
    
    @staticmethod
    def general_desciption():
        print("hey purchase fusion car somthing if you love to do drift somthing you shoould purchase BMW")
         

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



isinstance(car2,Car)






## __ using double underscore we can make attribute private 
# print(car1.__brand)
# car1.__model = "kiya"
# print(car1.get_Brand())
# print(car1.get_model)
# print(car1.__model)
# print(Car.general_desciption())
# print(car1.brand)
# print(f"{car2.brand}-{car2.model}")
# car1.full_name()
# car3 = ElectricCar("22v", "tata", "toyota")
# car4 = ElectricCar("22v")
# print(car4.battery_size)
# print(car3.full_name())