"""
    File: pokemon.py
    Author: Abdulaziz Mubarak
    Course: CSC 120, Fall 2024
    Purpose: This program reads a Pokeman file 
    and extracts its data, returning the maximum
    average stat of a pokemon based on the user's 
    input.
"""
def process(csv): 
    """reads a csv file and returns a list
  
    Parameters: csv: a file
  
    Returns: info: a list of data
    """
    # empty list
    info = []
    # opens a file in read mode
    f = open(csv, 'r')
    # stores the contents to list
    lines = f.readlines()
    # close file
    f.close()
    # for each line in lines 
    for line in lines:
        # exclude the first line
        if line[0] != "#":
            # add contents to a new list
            info.append(line.strip().split(","))
    return info

def make_dict(info):
    """makes a dictionary based on the file
    contents 
  
    Parameters: info: a list of data
  
    Returns: a organized dict of data
    """
    # empty dict
    poke_dict = {}
    # for every pokemon
    for pokemon in info:
        # store type
        type = pokemon[2]
        # store query stats
        if pokemon[10].isdigit():
            speed = int(pokemon[10])
        if pokemon[6].isdigit():    
            attack = int(pokemon[6])
        if pokemon[7].isdigit():
            defense = int(pokemon[7])
        if pokemon[5].isdigit():
            hP = int(pokemon[5])
        if pokemon[4].isdigit():
            total = int(pokemon[4])
        if pokemon[8].isdigit():
            sa = int(pokemon[8])
        if pokemon[9].isdigit():
            sd = int(pokemon[9])
        # add type to poke_dict
        if type not in poke_dict:
            poke_dict[type] = {
                "speed": [],
                "attack": [],
                "defense": [],
                "hP": [],
                "total":[],
                "specialdefense": [],
                "specialattack": []
            }
        # creates a dict with types and their values
        poke_dict[type]["speed"].append(speed)
        poke_dict[type]["attack"].append(attack)
        poke_dict[type]["defense"].append(defense)
        poke_dict[type]["hP"].append(hP)
        poke_dict[type]["specialattack"].append(sa)
        poke_dict[type]["specialdefense"].append(sd)
        poke_dict[type]["total"].append(total)

    return poke_dict

def user_query():
    """retrieves user input
  
    Parameters: None
  
    Returns: query
    """
    # stores user input
    query = input()
    return query.lower()

def type_avg(poke_dict, query):
    """makes the calculations and returns the
    maximum average for the query as well as 
    the pokemon type
  
    Parameters: poke_dict: a dict of pokemon
    data
                query: input from user
  
    Returns: print_dict: max average with pokemon
    type
    """
    # empty dicts
    averages_dict = {}
    print_dict = {}
    # maximum average var
    max_average = 0
    # average for stat
    t_average = 0
    # for all contents in poke_dict
    for type, stats in poke_dict.items():
        # make calculation based on user input
        if query == "speed":
            t_average = sum(stats["speed"]) / len(stats["speed"])
        elif query == "defense":
            t_average = sum(stats["defense"]) / len(stats["defense"])
        elif query == "hp":
            t_average = sum(stats["hP"]) / len(stats["hP"])
        elif query == "attack":
            t_average = sum(stats["attack"]) / len(stats["attack"])
        elif query == "total":
            t_average = sum(stats["total"]) / len(stats["total"])
        elif query == "specialattack":
            t_average = sum(stats["specialattack"]) \
            / len(stats["specialattack"])
        elif query == "specialdefense":
            t_average = sum(stats["specialdefense"]) \
            / len(stats["specialdefense"])
        # if the average is greater than zero
        if t_average > 0:
            # make new dict
            averages_dict[type] = t_average
            # store maximum average
            max_average = max(averages_dict.values())
    # for all contents in new dict
    for type, value in averages_dict.items():
        # if there is an equal value to max
        if value == max_average:
            # store it
            print_dict[type] = max_average
            
    return print_dict

def print_out(print_dict):
    """prints out the calculation
  
    Parameters: print_dict: calculated average 
    with type
  
    Returns: outputs value with type
    """
    # sort the dict
    sorted_poke = sorted(print_dict.items())
    # for each type and value
    for type, v in sorted_poke:
        # print the value and type
        print("{}: {}".format(type, v))
def main():
    """calls all functions and stores
    them to variables to work out each
    function
  
    Parameters: None
  
    Returns: functions everything
    """
    # store filename
    csv = input()
    # store function to variables to use
    info = process(csv)
    poke_dict = make_dict(info)
    # repeat until user presses enter
    while True:
        query = user_query()
        if query == "": 
            break
        print_dict = type_avg(poke_dict, query)
        print_out(print_dict)
main()