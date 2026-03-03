"""
This program reads in a file of people prints their names, counts them, and find
"""



people = []
age_total = 0
people_count = 0
current_year = 2026
current_month = 3
with open("records1.txt", "r") as file:
    people = file.readlines()

for person in people:
    person.strip()
    temp = person.split(",")
    temp = temp[1].strip()
    temp = temp.split("_")
    year = temp[0]

    print(person)
    print(year)
