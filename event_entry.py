from validation import valid_name, valid_date, valid_time
from validation import valid_reminder, valid_description

def display_events(events): 
    if len(events) == 0: 
        print("No events found.") 

    else: 
        print("\n===== ALL EVENTS =====") 

        for event in events: 
            print("Event ID:", event["id"])
            print("Name:", event["name"])
            print("Date:", event["date"]) 
            print("Time:", event["time"]) 
            print("Description:", event["description"]) 
            print("Reminder:", event["reminder"], "minutes before the event") 
            print("-" * 40) 

def add_event(events): 
    print("\n===== ADD NEW EVENT =====") 

    name = input("Enter event name: ")  

    while not valid_name(name): 
        print("Invalid event name.") 
        name = input("Enter event name again: ") 

    date = input("Enter event date (MM/DD/YYYY): ")   
       
    while not valid_date(date): 
        print("Invalid event date.") 
        date = input("Enter event date (MM/DD/YYYY): ") 

    time = input("Enter event time (HH:MM): ")
    while not valid_time(time): 
        print("Invalid time.") 
        time = input("Enter event time (HH:MM): ") 

    description = input("Enter event description: ")  
    while not valid_description(description): 
        print("Invalid description.") 
        description = input("Enter event description again: ") 

    reminder = input("Enter reminder time in minutes: ") 
    while not valid_reminder(reminder): 
        print("Invalid reminder time.") 
        reminder = input("Enter reminder again: ")
    new_id = 1

    for event in events: 
        if int(event["id"]) >= new_id: 
            new_id = int(event["id"]) + 1 

    new_event = {
        "id": str(new_id), 
        "name": name, 
        "date": date, 
        "time": time, 
        "description": description, 
        "reminder": reminder
    } 

    updated_events = events.copy()
    updated_events.append(new_event) 

    return updated_events  

def search_events(events): 
    matches = [] 

    print("\n===== SEARCH EVENTS =====") 
    print("1. Search by name") 
    print("2. Search by date") 

    choice = input("Enter your choice (1-2): ") 

    if choice == "1": 
        name = input("Enter event name: ") 

        while not valid_name(name): 
            print("Invalid event name.") 
            name = input("Enter event name again: ")

        for event in events: 
            if name.lower() in event["name"].lower(): 
                matches.append(event) 

    elif choice == "2": 
        date = input("Enter event date (MM/DD/YYYY): ") 

        while not valid_date(date): 
            print("Invalid event date.") 
            date = input("Enter event date again: ")
        
        for event in events: 
            if date == event["date"]: 
                matches.append(event) 

    else: 
        print("Invalid search choice") 
        return 

    if len(matches) == 0: 
        print("No matching events found.") 

    else: 
        display_events(matches)
    