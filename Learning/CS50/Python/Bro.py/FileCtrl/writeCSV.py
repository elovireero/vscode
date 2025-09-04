import csv

# csv = comma separeted values

employees = [["Name", "age", "Job"],
             ["Panam", 33, "Nomad"],
             ["V", "26", "Merc"],
             ["Johnny", 72, "Rockerboy / anarchist"]]

txt_data = "I like pizza!"

file_path = "output.csv"

try:
    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        #json.dump(employee, file, indent = 4)
        #for employee in employees:
            #file.write(employee + "\n") 
        print(f"csv file '{file_path}' was written")
except FileExistsError:
    print("That file already exists")