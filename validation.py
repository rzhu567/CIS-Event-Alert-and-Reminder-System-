def valid_name(name):
    if name == "": 
        return False 

    if "," in name or '"' in name:
        return False  

    for character in name: 
        if character != " ": 
            return True 
    return False 

def valid_date(date): 
    if len(date) != 10: 
        return False 

    if date[2] != "/" or date[5] != "/": 
        return False 

    if not date[0:2].isdecimal(): 
        return False 
    if not date[3:5].isdecimal(): 
        return False 
    if not date[6:10].isdecimal(): 
        return False 

    month = int(date[0:2]) 
    day = int(date[3:5]) 
    year = int(date[6:10]) 

    if month < 1 or month > 12: 
        return False 
    if year < 1: 
        return False 
    if month == 2: 
        if year % 400 == 0 and (year % 4 == 0 or year % 100 != 0): 
            max_day = 29
        else: 
            max_day = 28  
    elif month == 4 or month == 6 or month == 9 or month == 11: 
        max_day = 30
    else: 
        max_day = 31

    if day < 1 or day > max_day: 
        return False 

    return True  

def valid_time(time): 
    if len(time) != 5: 
        return False 

    if time[2] != ":": 
        return False 

    if not time[0:2].isdecimal(): 
        return False 
    if not time[3:5].isdecimal(): 
        return False 

    hour = int(time[0:2]) 
    minute = int(time[3:5]) 

    if hour < 0 or hour > 23: 
        return False 
    if minute < 0 or minute > 59: 
        return False 

    return True 

def valid_reminder(reminder): 
    if reminder.isdecimal(): 
        return True 

    return False 

def valid_description(description): 
   if "," in description or '"' in description: 
        return False 
   return True