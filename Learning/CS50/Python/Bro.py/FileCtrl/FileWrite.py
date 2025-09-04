import json


employee = {
    "Name": "Panam",
    "age": 33,
    "job": "Nomad"
}

txt_data = "I like pizza!"

file_path = "output.json"

try:
    with open(file_path, "a") as file:
        json.dump(employee, file, indent = 4)
        #for employee in employees:
            #file.write(employee + "\n") 
        print(f"json file '{file_path}' was written")
except FileExistsError:
    print("That file already exists")