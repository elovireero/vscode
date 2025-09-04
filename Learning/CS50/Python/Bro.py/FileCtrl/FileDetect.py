import os


file_path = "Bro.py/FileCtrl/test.txt"

if os.path.exists(file_path):
    print(f"The file '{file_path}' exists")

    if os.path.isfile(file_path):
        print("That is a file")
    elif os.path.isdir(file_path):
        print("This is a directory")

else:
    print(f"The file '{file_path}' does NOT exist")