import datetime as dt

class EventPlanner:
    def __init__(self, year):
        self.year = year
        self.events = {}
        
    def add_event(self, when, detail):
        when_temp = dt.datetime.strptime(f"{when}/{self.year}", "%d/%m/%Y")
        self.events[when_temp] = detail
    
    def remove_event(self, when):
        when_temp = dt.datetime.strptime(f"{when}/{self.year}", "%d/%m/%Y")
        if when_temp in self.events:
            self.events.pop(when_temp)
    
    def event_list(self):
        return dict(sorted(self.events.items()))