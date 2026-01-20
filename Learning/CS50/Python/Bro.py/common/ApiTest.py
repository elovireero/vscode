import requests
#print(requests.__version__)


base_url = "https://pokeapi.co/api/v2/"


def get_poke_info(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    #print(response)

    if response.status_code == 200:
        pokemon_data = response.json()
        return pokemon_data 
    else:
        print(f"Failed to retrieve data with code {response.status_code}")

while True:
    pokemon_name = input("Search for Pokemon: ")
    print()
    
    if pokemon_name == "":
        print("Byebye")
        break
    
    pokemon_info = get_poke_info(pokemon_name)

    if pokemon_info:

        height_m = pokemon_info["height"] / 10   
        weight_kg = pokemon_info["weight"] / 10  

        print(f"Name: {pokemon_info['name'].capitalize()}")
        print(f"Id: {pokemon_info['id']}")
        print(f"Height: {height_m} m")
        print(f"Weight: {weight_kg} kg")

