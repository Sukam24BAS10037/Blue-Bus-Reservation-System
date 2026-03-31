class Passenger:
    def __init__(self, name, phone, age):
        self.name = name
        self.phone = phone
        self.age = age

    def __str__(self):
        return f"{self.name} [Ph: {self.phone}] ({self.age}yrs)"