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