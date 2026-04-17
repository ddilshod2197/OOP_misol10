class Passenger:
    def __init__(self, name):
        self.name = name

class Bus:
    def __init__(self, seats):
        self.seats = seats
        self.passengers = []
    
    def buy_ticket(self, passenger):
        if len(self.passengers) < self.seats:
            self.passengers.append(passenger)
            print(f"✅ {passenger.name} uchun bilet sotildi!")
        else:
            print("❌ Uzr, avtobus to‘la!")

# Test
bus = Bus(3)
bus.buy_ticket(Passenger("Aziz"))
bus.buy_ticket(Passenger("Laylo"))
bus.buy_ticket(Passenger("Sardor"))
bus.buy_ticket(Passenger("Madina"))  # Xatolik
