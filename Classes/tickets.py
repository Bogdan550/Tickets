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

    def run(self):
        print("hello")
        for i, j in self.flights.items():
            print(
                f"""{i} {j.time_out} {j.time_in} 
{j.plane.free_bs() + j.plane.free_cs() + j.plane.free_es()}/{j.plane.bs + j.plane.es + j.plane.cs} 
{j.prices} руб.""")
        num = input()
        i = self.flights[num]
        print(f"НОМЕР РЕЙСА: {num}")
        print(f"ВЫЛЕТ: {i.time_out}")
        print(f"ВЫЛЕТ: {i.time_in}")
        print(f"ЭКОНОМ {i.plane.free_es()}/{i.plane.es + i.plane.cs + i.plane.bs}")
        print(f"КОМФОРТ {i.plane.free_cs()}/{i.plane.es + i.plane.cs + i.plane.bs}")
        print(f"БИЗНЕС {i.plane.free_bs()}/{i.plane.es + i.plane.cs + i.plane.bs}")

