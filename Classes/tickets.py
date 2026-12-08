from Plane import Plane
from Flight import Flight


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
        for i, j in self.flights.items():
            info = j.get_info()
            print(
                f"""{i} {info["ВЫЛЕТ"]} {info["ПРИЛЕТ"]} {sum((info["БИЗНЕС"], info["КОМФОРТ"], info["ЭКОНОМ"]))}/{info["ВМЕСТИМОСТЬ"]} {info["СТОИМОСТЬ"]} руб.""")

    def info_flight(self, num):
        info = self.flights[num].get_info().items()
        tickets = [["ТИП", "КЛАСС", "СВОБОДНО", "ЦЕНА"]] + [[str(i), info[i + 1][0], info[i + 1][1], info[5][1], info[6][i - 1]]for i in range(1, 4)]
        flight = dict((("НОМЕР РЕЙСА", num),info[0], info[1] ("БИЛЕТЫ", tickets)))
        for i, j in flight.items():
            if i != "БИЛЕТЫ":
                print(f"{i}: {j}")
            else:
                print(i + ":")
                for g in j:
                    g: str
                    print(f"{g[0].ljust(10)}{g[1].ljust(10)}{g[2].ljust(20)}{g[3]}")

    def info_ticket(self):
        pass
    def run(self):
        print("hello")
        self.info_flights()
        num = input("Введите номер рейса: ")
        self.info_flight(num)
        type_flight = input("Введите тип класса: ")


t = Tickets([Flight(), Flight(), Flight()])

t.info_flights()