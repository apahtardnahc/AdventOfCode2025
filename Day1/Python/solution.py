input = []
input2 = [
        "L68",
        "L30",
        "R48",
        "L5",
        "R60",
        "L55",
        "L1",
        "L99",
        "R14",
        "",
        "L82"
    ]
with open("../input.txt", "r") as file:
    for line in file:
        input.append(line.strip())


"""
Looping through input and then adding and taking away numbers and checking if 
the turn is ever on 0
"""
# Dial starts by pointing at 50
dial = 50
count = 0

"""
There is R/L then a number so we can 
get the length minus the first command then convert the rest using a for loop 

"""
def convert_command(x):
    # take 0 index
    # this is the command and determines the direction 
    command_string = x[0]

    # take the rest of the index starting at 1 to the max 
    # tried splicing let's just do with for loop
    """

    for index, char in enumerate(x):
        # if index is 0 ignore 
        if index == 0:
            return
    """
    int_value = int(x[1:].strip())
    
    match command_string:
        case "L":
            return -1 * int_value
        case "R":
            return int_value
 

for line in input:
    current_command = convert_command(line)
    dial = (dial + current_command) % 100
    
    if(dial == 0):
        count += 1

print("Answer", count)
