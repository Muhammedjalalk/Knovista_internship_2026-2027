from abc import ABC,abstractclassmethod

class Vehicle(ABC):
    @abstractclassmethod
    def start(self):
        pass

    def stop(self):
        pass
class Car(Vehicle):
    def start(self):
        print("Start Car")

    def stop(self):
        print("Stop car")


ca=Car()
ca.start()
ca.stop()