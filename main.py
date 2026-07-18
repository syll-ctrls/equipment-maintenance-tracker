#import csv module
import csv

#current data rows as dictionary objects
equipments = [{ 'ID' : 'A001','Name': 'ECG',
                'Status' : 'Green', 'Maintenance Status' : 'Active'},
              { 'ID' : 'F578', 'Name' :  'Spirometer',
                'Status' : 'Orange', 'Maintenance Status' : 'Active'},
              { 'ID' : 'B761', 'Name' : 'Oxymeter',
                'Status' : 'Orange', 'Maintenance Status' : 'Inactive'}]

print("\nCurrent Equipment List:")
for x in equipments:
        print("ID:", x["ID"])
        print("Name:", x["Name"])
        print("Status:", x["Status"])
        print("Maintenance Status:", x["Maintenance Status"])
        print("-" * 20) 

while True:
    equipments.append(
        {
            'ID' : input('Enter ID: '),
            'Name' : input('Enter Name: '),
            'Status' : input('Enter Status: '),
            'Maintenance Status' : input('Enter Maintenance Status: ')
        }
    )
    print("\nCurrent Equipment List:")
    for x in equipments:
        print("ID:", x["ID"])
        print("Name:", x["Name"])
        print("Status:", x["Status"])
        print("Maintenance Status:", x["Maintenance Status"])
        print("-" * 20) 
    cont = input("Add another? (y/n): ")
    if cont.lower() != 'y':     #.lower() to convert input to lowercase characters
        break

#field names / column titles
fields = ['ID', 'Name', 'Status', 'Maintenance Status']

#name of csv file
filename = "equipments_record.csv"

#writing to csv file
with open(filename, 'w') as csvfile:    #with open - open file safely using a context manager
    #creating a csv dict writer object
    writer = csv.DictWriter(csvfile, fieldnames = fields)

    #writing headers (field names/column)
    writer.writeheader()

    #writing datarows   (write all dictionaries as csv rows)
    writer.writerows(equipments)




    

