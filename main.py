class vehicle:
    def __init__(self,name,maxspeed,mileage):
        self.name = name
        self.maxspeed = maxspeed
        self.mileage = mileage

class bus(vehicle):
    pass 

schoolbus = bus("Mercedes",120,1.5)
print(schoolbus.name, schoolbus.maxspeed, schoolbus.mileage)