
from datetime import date

print("Student Event Registration")

first = input("Enter first name: ")
last = input("Enter last name: ")
section = input("Enter section: ")
event = input("Enter event name: ")
year = int(input("Enter event year: "))
month = int(input("Enter event month: "))
day = int(input("Enter event day: "))

name = first.strip().title() + " " + last.strip().title()

event_date = date(year, month, day)

print("\nStudent Event Registration Summary")
print("Name:", name)
print("Name Code:", name.upper())
print("Section:", section.strip().upper())
print("Event:", event.strip().title())
print("Event Date:", event_date.strftime("%B %d, %Y"))
print("Language Used: Python")
print("String Feature Used: strip(), title(), upper()")
print("Date/Time Feature Used: datetime")

print("\nRegistration record created successfully.")
