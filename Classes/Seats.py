class Seat:
    def __init__(self):
        self.__taken = False
        self.__name = None

    def set_seat(self):
        self.__taken = not self.__taken

    def get_taken(self):
        return self.__taken
    def get_name(self):
        return self.__name

class BusinessSeat(Seat):
    name_cls = "БИЗНЕС"
    def __init__(self, name):
        super().__init__()
        self.name = name

class ComfortSeat(Seat):
    name_cls = "КОМФОРТ"
    def __init__(self, name):
        super().__init__()
        self.name = name

class EconomySeat(Seat):
    name_cls = "ЭКОНОМ"
    def __init__(self, name):
        super().__init__()
        self.name = name
