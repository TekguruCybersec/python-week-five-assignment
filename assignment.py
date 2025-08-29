
# Base class representing a general vehicle
class Vehicle:
    
    # The constructor method to initialize a new Vehicle object.
    # It takes make, model, and year as arguments and sets them as attributes.
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.is_running = False  # A default attribute to track if the vehicle is on

    # Method to start the vehicle
    def start_engine(self):
        
        if not self.is_running:
            self.is_running = True
            print(f"The {self.year} {self.make} {self.model} engine has started.")
        else:
            print(f"The {self.model} is already running.")

    # Method to stop the vehicle
    def stop_engine(self):
        
        if self.is_running:
            self.is_running = False
            print(f"The {self.year} {self.make} {self.model} engine has stopped.")
        else:
            print(f"The {self.model} is already off.")

    # Method to get a summary of the vehicle
    def get_info(self):
        
        return f"Vehicle: {self.year} {self.make} {self.model}"

# Subclass representing a Car, inheriting from Vehicle
class Car(Vehicle):
    

    # The constructor for the Car class.
    # It calls the parent's constructor using super() and adds a new attribute.
    def __init__(self, make, model, year, num_doors):
        # Call the constructor of the parent class (Vehicle)
        super().__init__(make, model, year)
        # Add a new attribute specific to the Car class
        self.num_doors = num_doors

    # A method unique to the Car class
    def honk(self):
       
        print("Honk! Honk!")

    # Demonstrating polymorphism by overriding the get_info method
    def get_info(self):
        
        # Call the parent's get_info for a base string and add to it
        base_info = super().get_info()
        return f"{base_info} with {self.num_doors} doors."

# --- Creating and using objects ---

# Create an instance of the Vehicle class
print("--- Using the Vehicle class ---")
my_truck = Vehicle("Ford", "F-150", 2021)
print(my_truck.get_info())
my_truck.start_engine()
my_truck.start_engine()
my_truck.stop_engine()
print("\n")

# Create an instance of the Car class
print("--- Using the Car class ---")
my_car = Car("Honda", "Civic", 2023, 4)
print(my_car.get_info())  # This uses the overridden method in the Car class
my_car.start_engine()  # This method is inherited from the Vehicle class
my_car.honk() # This method is unique to the Car class
my_car.stop_engine()
