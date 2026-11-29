from Plane import Plane
from Flight import Flight
class Tickets:
    def __init__(self, flights):
        self.flights = {f"{flights[i].plane.name[:2]}{str(flights[i].time_fl)[:2]}{i}{i*2%10}": flights[i] for i in range(len(flights))}
        self.lst_ind = len(flights) - 1

    def add_flight(self, fl):
        self.lst_ind += 1
        self.flights[f"{fl.plane.name[:2]}{str(fl.time_fl)[:2]}{self.lst_ind}{self.lst_ind*2%10}"] = fl
    def del_flight(self, fl_ind):
        del self.flights[fl_ind]

    def run(self):
        pass