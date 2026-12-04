
print("Student Event Registration")

first = input("Enter first name: ")
last = input("Enter last name: ")
section = input("Enter section: ")
event = input("Enter event name: ")
year = input("Enter event year: ")
month = input("Enter event month: ")
day = input("Enter event day: ")

name = first.strip().title() + " " + last.strip().title()

print("\nStudent Event Registration Summary")
print("Name:", name)
print("Name Code:", name.upper())
print("Section:", section.strip().upper())
print("Event:", event.strip().title())
print("Year:", year)
print("Month:", month)
print("Day:", day)
