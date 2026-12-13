import csv 

def load_events(): 
    events = [] 

    file = open("event_reminders.csv", "r") 
    reader = csv.reader(file) 
    next(reader) # Skip the header row 

    for row in reader: 
        event = {
            "id": row[0],
            "name": row[1], 
            "date": row[2],    
            "time": row[3], 
            "description": row[4], 
            "reminder": row[5] 
        }

        events.append(event) 
    file.close() 

    return events  

def save_events(events): 
    file = open("event_reminders.csv", "w") 

    print("id,name,date,time,description,reminder", file=file) 

    for event in events:
        print(event["id"], 
              event["name"], 
              event["date"], 
              event["time"], 
              event["description"], 
              event["reminder"], 
              sep=",", file=file) 
    file.close()