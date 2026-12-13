# Event Alert and Reminder System

## About the Project

This is a Python project that we are creating to help users keep track of important events, assignments, meetings, and deadlines. Users will be able to add events, set reminders, and check for upcoming events so they do not forget them.

We are using a CSV file to store event information so the data will still be available after the program is closed.

## Features

Our program is planned to allow users to:

- View all events
- Add a new event
- Search for an event by name or date
- Edit or delete an existing event
- Set a reminder
- Check upcoming alerts
- Save and load events using a CSV file

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Runs the program and displays the main menu |
| `file_manager.py` | Reads and saves the CSV file |
| `event_entry.py` | Views, adds, and searches for events |
| `event_updates.py` | Edits and deletes events and sets reminders |
| `reminder_manager.py` | Checks and displays upcoming alerts |
| `validation.py` | Checks whether user input is valid |
| `events.csv` | Stores event information |
| `test_cases.md` | Keeps track of our tests |
| `README.md` | Explains the project |

## Event Data

Each event has an ID, name, date, time, description, and reminder in minutes. The initial CSV file can contain sample events like these:

```csv
id,name,date,time,description,reminder
1,Final Exam,2026-12-18,10:00,Python exam,60
2,Team Meeting,2026-12-19,14:00,Project discussion,30
3,Assignment,2026-12-20,23:59,Submit report,120
```

We can create this file in Excel and save it as a CSV file called `event_reminders.csv`. Dates should use MM/DD/YYYY and times should use the 24-hour HH:MM format.

If we change the CSV in Excel, we need to save and close it before restarting the Python program.

## How to Run the Program

1. Make sure Python 3 is installed.
2. Open the project folder in VS Code.
3. Make sure `events.csv` is in the same folder as `main.py`.
4. Once the Python files are ready, open the terminal and enter:

   ```bash
   python main.py
   ```

The project uses Python's built-in `csv` and `datetime` modules.

## Main Menu

```text
===== EVENT ALERT AND REMINDER SYSTEM =====
1. View all events
2. Add an event
3. Search for an event
4. Edit an event
5. Delete an event
6. Set a reminder
7. Check upcoming alerts
8. Exit
```

For example, if an event starts at 10:00 AM and the reminder is set to 60 minutes, the program will display an alert when the user checks between 9:00 AM and 10:00 AM. The program does not send notifications when it is closed.

## Team Members

**Robin Zhu:**
- Main menu and CSV file handling
- View, add, and search events
- Input validation

**Gonzalo Morales-Santana:**
- Edit and delete events
- Set reminders
- Check and display alerts

Both team members will work together to combine their code, test the program, fix errors, and prepare the final project.

## Testing

We will test the program by adding, searching, editing, and deleting events, entering invalid information, checking reminder times, and restarting the program to make sure the events are saved. We will also test what happens when the CSV is empty or cannot be saved.

## Project Status

This project is currently in development.
