import csv

with open ('people.csv', 'r',encoding="utf-8",newline='') as csvfile:

    dict_reader = csv.DictReader(csvfile)

    for row in dict_reader:
        print(row)