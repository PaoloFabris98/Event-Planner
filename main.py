import eventPlanner as ep

def main():
    planner = ep.EventPlanner(2025)

    print("Aggiungo alcuni eventi...")
    planner.add_event("05/10", "Compleanno di Marco")
    planner.add_event("23/12", "Cena di Natale")
    planner.add_event("01/01", "Capodanno")
    planner.add_event("15/08", "Ferragosto")
    
    print("\nLista eventi (ordinata per data):")
    for date, event in planner.event_list().items():
        print(date.strftime("%d/%m/%Y"), "→", event)
    
    print("\nRimuovo l'evento del 15/08:")
    planner.remove_event("15/08")
    
    print("\nLista aggiornata:")
    for date, event in planner.event_list().items():
        print(date.strftime("%d/%m/%Y"), "→", event)
    
    
if __name__ == "__main__":
    main()