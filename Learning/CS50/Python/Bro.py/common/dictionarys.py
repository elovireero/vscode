

capitals = {"USA": "Washington D.C",
            "India": "New Delhi",
            "China": "Beijing",
            "Finland": "Helsinki"}


# capitals.update({"Germany": "Berlin"})
# capitals.update({"USA": "Turku"})
# capitals.pop("China")

# keys = capitals.keys()


#for key in capitals.keys():
#    print(key)

#for value in capitals.values():
#    print(value)

items = capitals.items()
for key, value in capitals.items():
    print(f"{key}: {value}") 