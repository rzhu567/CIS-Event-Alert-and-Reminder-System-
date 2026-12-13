from file_manager import load_events, save_events
from event_entry import display_events, add_event, search_events
def display_menu(): 
    print("\n===== EVENT ALERT AND REMINDER SYSTEM =====") 
    print("1. View all events") 
    print("2. Add an event") 
    print("3. Search for an event") 
    print("4. Edit an event") 
    print("5. Delete an event") 
    print("6. Set a reminder") 
    print("7. Check upcoming alerts")
    print("8. Exit") 

def main(): 
    events = load_events()
    choice = "" 

    while choice != "8": 
        display_menu() 
        choice = input("Enter your choice (1-8): ") 

        if choice == "1": 
            display_events(events) 

        elif choice == "2": 
            updated_events = add_event(events) 
            save_events(updated_events) 
            events = updated_events
            print("Event added successfully!")

        elif choice == "3": 
            search_events(events) 
        elif choice == "4": 
            print("Edit event") 
        elif choice == "5": 
            print("Delete event")  
        elif choice == "6": 
            print("Set reminder") 
        elif choice == "7": 
            print("Check alerts") 
        elif choice == "8": 
            print("Goodbye!")

        else: 
            print("Invalid choice. Please try again.")  
main()

