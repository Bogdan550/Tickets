from Plane import Plane
from Flight import Flight
import Seats


class Tickets:
    def __init__(self, flights):
        self.flights = {f"{flights[i].plane.name[:2]}{str(flights[i].time_fl)[:2]}{i}{i * 2 % 10}": flights[i] for i in
                        range(len(flights))}
        self.lst_ind = len(flights) - 1

    def add_flight(self, fl):
        self.lst_ind += 1
        self.flights[f"{fl.plane.name[:2]}{str(fl.time_fl)[:2]}{self.lst_ind}{self.lst_ind * 2 % 10}"] = fl

    def del_flight(self, fl_ind):
        del self.flights[fl_ind]

    def info_flights(self):
        print("№" + " "*10 + "ВЫЛЕТ" + " "*6 + "ПРИЛЕТ" + " "*6 + "СВОБОДНЫХ МЕСТ" + " "*6 + "ЦЕНА ОТ")
        for i, j in self.flights.items():
            info = j.get_info()
            prc = ""
            if info["ЭКОНОМ"] != 0:
                prc = f"""{info["СТОИМОСТЬ"][0]} руб."""
            elif info["КОМФОРТ"] != 0:
                prc = f"""{info["СТОИМОСТЬ"][1]} руб."""
            elif info["БИЗНЕС"] != 0:
                prc = f"""{info["СТОИМОСТЬ"][2]} руб."""
            else:
                self.del_flight(i)
                continue
            print(
                f"""{i.ljust(10)} {info["ВЫЛЕТ"].ljust(10)} {info["ПРИЛЕТ"].ljust(11)} {(str(sum((info["БИЗНЕС"], info["КОМФОРТ"], info["ЭКОНОМ"])))+"/"+str(sum(info["ВМЕСТИМОСТЬ"]))).ljust(20)}{prc}""")

    def info_flight(self, num):
        info = list(self.flights[num].get_info().items())
        tickets =[[str(i), info[i + 1][0], info[i + 1][1], info[5][1][i - 1], f"{info[6][1][i - 1]}"]for i in range(1, 4)]
        flight = dict((("НОМЕР РЕЙСА", num),info[0], info[1], ("БИЛЕТЫ", tickets)))
        for i, j in flight.items():
            if i != "БИЛЕТЫ":
                print(f"{i}: {j}")
            else:
                print(i + ":")
                print("ТИП".ljust(10) + "КЛАСС".ljust(10) + "СВОБОДНО".ljust(16) + "ЦЕНА ОТ")
                for g in j:
                    g: str
                    prc = ""
                    if int(g[2]) == 0:
                        prc = "БИЛЕТОВ НЕТ"
                    else:
                        x = f"{g[4]} руб."
                    print(f"{g[0].ljust(10)}{g[1].ljust(10)}{(str(g[2]) +'/' +str(g[3])).ljust(16)}{prc}")


    def info_seat(self, num, type):
        t = {
            3: self.flights[num].plane.es,
            2: self.flights[num].plane.cs,
            1: self.flights[num].plane.bs
        }
        seats = t[type]
        sim = "abcdefghij"
        w = len(seats[0])
        row = sum((len(i[1]) for i in sorted(t.items(), key=lambda x:x[0])[:type-1]))
        scheme = {4:((0, 2),(2, 4)),
                  6:((0, 3),(3, 6)),
                  7:((0,2),(2, 5),(5, 7)),
                  8:((0,2),(2, 6),(6, 8)),
                  9:((0,3),(3, 6),(6, 9)),
                  10:((0,3),(3, 7),(7,10))
                  }
        aisle = " " * 5
        print()
        print(" "*6 + aisle.join(("  ".join(list(sim[s:f])) for s,f in scheme[w])))
        print()
        for i in range(len(seats)):
            print(str(row + i+1).rjust(3).ljust(6) + aisle.join(("  ".join(["h" if not j.get_taken() else "X" for j in seats[i][s:f]]) for s,f in scheme[w])))

    def buy_ticket(self, num, name):
        pln = self.flights[num].plane
        sim = "abcdifghij"
        w = len(self.flights[num].plane.bs[0])
        seats = pln.bs + pln.cs + pln.es
        x = sim.find(name[0])
        y = int(name[1:]) - 1
        seat = seats[y][x]
        if not seat.get_taken():
            seat.set_seat()
            flt = self.flights[num]
            prc = {
                    "ЭКОНОМ": flt.prices[0],
                    "КОМФОРТ": flt.prices[1],
                    "БИЗНЕС": flt.prices[2]
                   }
            out = {"БИЛЕТ": pln.mes + pln.mcs + pln.mbs - pln.free_es() - pln.free_cs() - pln.free_bs(),
                   "РЕЙС": num,
                   "ВЫЛЕТ": flt.time_out,
                   "ПРИЛЕТ": flt.time_in,
                   "КЛАСС": seat.name_cls,
                   "МЕСТО": name,
                   "ЦЕНА": prc[seat.name_cls]}
            ctgr = list(out.keys())
            mng = list(out.values())
            print("".join((i.ljust(10) for i in ctgr)))
            print("".join((str(i).ljust(10) for i in mng)))
        else:
            print("ЭТО МЕСТО УЖЕ ЗАНЯТО")
            self.buy_ticket(num, input("Введите номер места: "))

    def run(self):
        print("hello")
        self.info_flights()
        num = input("Введите номер рейса: ")
        self.info_flight(num)
        type_flight = input("Введите тип класса: ")


t = Tickets([Flight(), Flight(), Flight()])

t.info_flights()
num = input("Введите номер рейса: ")
t.info_flight(num)
t.info_seat(num, 1)
t.info_seat(num, 2)
t.info_seat(num, 3)
t.buy_ticket(num, input("Введите номер места: "))