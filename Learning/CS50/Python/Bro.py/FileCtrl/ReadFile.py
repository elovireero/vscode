import json
import csv

file_path = "output.json"


try:
    with open(file_path, "r") as file:
        content = csv.reader(file)
        #content = file.read()   #txt file
        #content = json.load(file)   #json file
        for line in content:
            print(line)
        
        #print(content)

except FileNotFoundError:
    print("That file was not found")
