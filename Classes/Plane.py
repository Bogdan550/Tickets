from Seats import BusinessSeat, ComfortSeat, EconomySeat, Seat
from random import choice, randint
class Plane:
    def __init__(self):
        self.name = self.made_name()
        self.mes = self.made_ES()
        width = self.made_width(self.mes)
        self.mbs = self.made_BS(self.mes) // width * width
        self.mcs = self.made_CS(self.mes) // width * width
        self.mes = self.mes // width * width
        sim = "abcdefghij"
        self.bs = [[BusinessSeat(str(i) + j) for j in sim[:width]] for i in
                   range(1, self.mbs // width + 1)]
        self.cs = [[ComfortSeat(str(i) + j) for j in sim[:width]] for i in
                   range(self.mbs // width + 1, self.mbs // width + self.mcs // width + 1)]
        self.es = [[EconomySeat(str(i) + j) for j in sim[:width]] for i in
                   range(self.mbs // width + self.mcs // width + 1, self.mbs // width + self.mcs // width + self.mes // width + 1)]

    @staticmethod
    def made_name():
        names = ["samoletik", "sushka", "kartina", "dagar"]
        return choice(names)

    def made_width(self, mes):
        if mes <= 140:
            width = choice((4, 6))
        elif mes <= 180:
            width = 6
        elif mes <= 240:
            width = choice((6, 8))
        elif mes <= 280:
            width = randint(7, 9)
        else:
            width = randint(9, 10)
        return width
    @staticmethod
    def made_BS(es):
        if es  <= 180:
            return randint(6, 12)
        elif es <= 220:
            return randint(13, 20)
        return randint(20, 28)

    @staticmethod
    def made_CS(es):
        if es <= 150:
            return randint(4, 18)
        elif es <= 220:
            return randint(10, 30)
        return randint(20, 40)

    @staticmethod
    def made_ES():
        return randint(100, 270)

    def free_bs(self):
        f = sum((len([j for j in i if not j.get_taken()]) for i in self.bs ))
        return f

    def free_cs(self):
        f = sum((len([j for j in i if not j.get_taken()]) for i in self.cs ))
        return f

    def free_es(self):
        f = sum((len([j for j in i if not j.get_taken()]) for i in self.es ))
        return f