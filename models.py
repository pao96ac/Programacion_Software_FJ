from abc import ABC, abstractmethod

# Base class for the system
class Entity(ABC):
    def __init__(self, id_number):
        self.id_number = id_number

# Client class with private attributes
class Client(Entity):
    def __init__(self, id_number, full_name, email):
        super().__init__(id_number)
        self.__name = full_name 
        self.__email = email

    def get_name(self):
        return self.__name

# Main abstract class for Services
class Service(ABC):
    def __init__(self, service_type, price):
        self.service_type = service_type
        self.price = price

    @abstractmethod
    def calculate_total(self):
        pass

# Service 1: Room Reservations (Hours)
class RoomService(Service):
    def __init__(self, price, hours):
        super().__init__("Room", price)
        self.hours = hours
    def calculate_total(self):
        return self.price * self.hours

# Service 2: Equipment Rental (Days)
class EquipmentService(Service):
    def __init__(self, price, days):
        super().__init__("Equipment", price)
        self.days = days
    def calculate_total(self):
        return self.price * self.days

# Service 3: Specialized Consultancy (Sessions)
class ConsultancyService(Service):
    def __init__(self, price, sessions):
        super().__init__("Consultancy", price)
        self.sessions = sessions
    def calculate_total(self):
        return self.price * self.sessions