import csv 

def load_events(): 
    events = [] 

    file = open("event_reminder.csv", "r") 
    reader = csv.reader(file) 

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