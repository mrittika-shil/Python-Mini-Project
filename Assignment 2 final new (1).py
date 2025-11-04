# title
#
# File: timetable.py
# Author: Mrittika Shil
# Student ID: 110425805
# Email ID: shimy033@mymail.unisa.edu.au
# This is my own work as defined by
# the University's Academic Misconduct Policy.
#

''' 
#defining main functions of the time table
'''
def main():
    timetable = []
   
    # print name and Id
    print_name_and_id()
        
    while True:
        timetable = sort(timetable)
        
        print("Timetable Main Menu")
        print("=================================================")
        print("1. Adding New Event")
        print("2. Updating Event")
        print("3. Removing Event")
        print("4. Viewing complete Timetable")
        print("5. Saving Timetable")
        print("6. Loading Timetable")
        print("7. Finding Timetable")
        print("8. Exit timetable")
        print("=================================================")
    
        option = input("Please select an option (1-8): ")
        
        if option == "1":
            print("Adding a New event")
            timetable = add_newevent(timetable)
        elif option == "2":
            print("Updating an event")
            timetable = update_event(timetable)
        elif option == "3":
            print("Removing an event")
            timetable = remove_event(timetable)
        elif option == "4":
            print("Viewing complete Timetable")
            print_weekly_timetable(timetable)
        elif option == "5":
            print("Saving a Timetable")
            save(timetable)
        elif option == "6":
            print("Loading a Timetable")
            timetable=load()
        elif option == "7":
            print("Finding a Timetable")
            timetable = find_timetable(timetable)
        elif option == "8":
            print("Exiting the program. Goodbye!")
            return
        else:
            print("please try again, it's an invalid trial.")
        print()

''' 
#defining add event to the timetiable, for adding the eventmy clues are inputting day, title, location , begining time and finishing time
'''
def add_newevent(timetable):
    print("\ncreation of a new event to your timetable...")
    
    event = {
        'day': '',
        'begining_time': '',
        'finishing_time': '',
        'title': '',
        'place': ''
    }
    day=input("event day:")


    begining_time = input("event begining_time (HHMM): ")
    if isTimeCorrect(begining_time):
        event['begining_time'] = begining_time
    else: 
        print("Your data is invalid.")
        return timetable
    
    finishing_time = input("event finishing_time: ")
    if isTimeCorrect(finishing_time):
        event['finishing_time'] = finishing_time
    else: 
        print("Your data is invalid.")
        return timetable
    
    title = input("event title: ")
    if title != '':
        event['title'] = title
    else: 
        print("title can not be empty.")
        return timetable    
    
    place = input("event place: ")

    event = {
        'day': day,
        'begining_time': begining_time,
        'finishing_time': finishing_time,
        'title': title,
        'place': place
    }

    # check_overrun(event, timetable)   #wrong example
    if not check_overrun(timetable, event):   
        timetable.append(event)
    else:
        print("OMG!overrun events found.")
    return timetable

def check_overrun(timetable, new_event):
    isOverlap = False   # boolean variable

    for event in timetable:        
        if event['day'].lower() == new_event['day'].lower():
            # 1. finishing_time of NE can not greater than the begining_time of OE
            # 2. begining_time of NE can not smaller than the finishing_time of OE
            if new_event['begining_time'] < event['finishing_time'] and new_event['finishing_time'] > event['begining_time']:
                isOverlap = True

    return isOverlap

''' 
#Defining update event for the timetable
#My query options are day, begining time, finishing time, place
'''
def update_event(timetable):
    day=input("event day: ")
    begining_time=input("event begining_time: ") 
    finishing_time=input("event finishing_time: ")
    place=input("event place: ")

    return timetable

''' 
#Defining delete event for the timetable
#My query options are day, begining time, finishing time, place
'''
def remove_event(timetable):
    day=input("event day: ")
    begining_time=input("event begining_time: ") 
    finishing_time=input("event finishing_time: ")
    place=input("event place: ")

    return timetable

''' 
#Defining the print of weekly time table
'''
def print_weekly_timetable(timetable):
    """Print the list of timetable in a table format."""
    print("\nViewing weekly complete timetable...")
    if not timetable:
        print("timetable is not available.")
        return
    print(f"{'day':<10} {'begining_time':<12} {'title':<15} {'finishing_time':<10}  {'place':<12}")
    # limit the maximum length.
    print("="*60)
    for event in timetable:
        # control the maximum length of each row.
        print(f"{event['day']:<10} {event['begining_time']:<12} {event['title']:<15} {event['finishing_time']:<10} {event['place']:<12}")


''' 
#defining the save timetable option
'''
def save(timetable):
    file_name = input("Name of the file: ")
    try:
        with open(file_name, 'w', encoding='utf-8') as saveFile:
            for event in timetable:
                if len(event) < 5:
                    line = f"{event['day']},{event['begining_time']},{event['finishing_time']},{event['title']},"
                else:
                    line = f"{event['day']},{event['begining_time']},{event['finishing_time']},{event['title']},{event['place']}"
                saveFile.write(line + "\n")
        print("successful in saving data.")
    except Exception as e:
        print("Failed in saving data.")

''' 
#Defining the load option for the timetable
'''

def load():
    file_name = input("Name of the file: ")
    try:
        timetable = []
        with open(file_name, 'r', encoding='utf-8') as inputFile:
            for event in inputFile:
                fields = event.strip().split(',')
                if len(fields) < 5:
                    fields.append('')
                day, title, begining_time,finishing_time, place = fields
                program = {
                    'day': day,
                    'begining_time': begining_time,
                    'finishing_time': finishing_time,
                    'title': title,
                    'place': place
                }
                timetable.append(program)
        print("successful loading data.")
    except Exception as e:
        print(f"Failed to load data: {e}")
    return timetable

''' 
#Author information to print
'''

def print_name_and_id():
    name = "Mrittika Shil"  
    student_id = "110425805" 
    email_address="shimy033@mymail.unisa.edu.au" 

    print(f"Name: {name}")
    print(f"ID: {student_id}")
    print(f"email: {email_address}")


''' 
#defining the sorting option for the timetable
'''

def sort(timetable):
    return sorted(timetable, key=lambda event: (event['day'], event['begining_time']))

def sort_schedule(timetable):
    return sorted(timetable, key=lambda schedule: (schedule['day'], schedule['begin_time']))
'''
#defining the correct time to check the validity
'''
def isTimeCorrect(time):
    timeCorrect = False
    if time != '' and len(time) == 4 and time.isdigit():
        hour = int(time[0:2])
        minute = int(time[2:4])
        if 0 <= hour <= 23 and 0 <= minute <= 59:
            timeCorrect = True
        else:
            print("Format is not correct")
    else:
        print("Format is not correct")
    
    return timeCorrect

'''
#defining the find event options
'''

def find_timetable(timetable):
    print("Fields within the event:\nday, title, begining_time, finishing_time, place")
    # For user hint-input the field and value as a key word search
    field = input('Field: ').strip().lower()
    value = input('Value: ').lower()
    results=[]
    #file_name = input("file name: ")
    for event in timetable:
        if event[field].lower() == str(value).lower():  
            results.append(event)


    print(f"{'day':<10} {'begining_time':<12} {'title':<15} {'finishing_time':<10}  {'place':<12}")
    # limit the maximum length.
    print("="*60)
    for event in results:
        # control the maximum length of each row.
        print(f"{event['day']:<10} {event['begining_time']:<12} {event['title']:<15} {event['finishing_time']:<10} {event['place']:<12}")

    return timetable

main()