

def day_of_week(day):
    match day:
        case 1:
            return "It is monday"
        case 2:
            return "It is tuesday"
        case 3:
            return "It is wednesday"
        case 4:
            return "It is thursday"
        case 5:
            return "It is friday"
        case 6:
            return "It is saturday"
        case 7:
            return "It is sunday"
        case _:
            return "Not a valid day"
        
print(day_of_week(5))