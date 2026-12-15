from random import randint, choice
from Plane import Plane
class Flight:
    def __init__(self):
        self.plane = Plane()
        time = self.time(self.plane.mbs + self.plane.mes + self.plane.mcs)
        self.time_out = time[0]
        self.time_in =  time[1]
        self.time_fl = self.time_flight(time[0], time[1])
        self.prices = self.prices(self.time_fl)

    @staticmethod
    def time(s):
        time_out = [randint(0, 23), randint(0,59)]
        time_in = [None, randint(0,59)]
        if s <= 200:
            dif = randint(1, 4)
        else:
            dif = randint(3, 7)
        time_in[0] = (time_out[0] + dif) % 24
        return f"{time_out[0]:02d}:{time_out[1]:02d}", f"{time_in[0]:02d}:{time_in[1]:02d}"
    @staticmethod
    def prices(t):
        if t <= 210:
            es = choice([randint(7000, 15000)] + [randint(30000, 50000)]*3)
        elif t <= 330:
            es = choice([randint(15000, 25000)] + [randint(45000, 80000)]*4)
        else:
            es = choice([randint(25000, 40000)] + [randint(50000, 100000)]*5)
        cs = es*randint(13, 20) // 10
        bs = es*randint(30, 50) // 10
        return bs, cs, es

    @staticmethod
    def time_flight(to, ti):
        ho, mo = map(int, to.split(":"))
        hi, mi = map(int, ti.split(":"))
        return (hi - ho) % 24 * 60 + hi - ho

    def get_info(self):
        return {"ВЫЛЕТ":self.time_out, "ПРИЛЕТ": self.time_in,"БИЗНЕС": self.plane.free_bs(),"КОМФОРТ": self.plane.free_cs(), "ЭКОНОМ": self.plane.free_es(),\
            "ВМЕСТИМОСТЬ":(self.plane.mbs , self.plane.mcs, self.plane.mes),"СТОИМОСТЬ": self.prices}
