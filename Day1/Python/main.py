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
def get_single_digit_command(x):
    # Return the rotation + the value 
    int_value = int(x[1])
    match x[0]:
        case "L":
             return -1 * int_value
        case "R":
            return int_value
    return 0

def get_double_digit_command(y):
    # Generating int value based on index 1 and 2 for double digit
    int_value = int(y[1] + y[2])
    match y[0]:
        case "L":
             return -1 * int_value
        case "R":
            return int_value
    return 0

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

    
def get_command(line):
    # check length 
    # Length of 0 ignore 
    # Length of 1 is just rotation can be ignored
    # Legnth of 2 is rotation and a single digit number 
    # Length of 3 is a rotation and a double digit number 
    command_length = len(line)

    match command_length:
        case 0:
            return 0
        case 1:
            return 0
        case 2:
            # do something here
            return get_single_digit_command(line)
        case 3:
            # do something here
            return get_double_digit_command(line)

    # 0 - rotation if L then - if R then + 
    # 1 and 2 - number to rotate by 
    

for command in input2:
    converted_command = get_command(command)
    current_command = convert_command(command)
   # print(convert_command(command))
   # print(command, converted_command)
    dial += current_command
    # print(dial)
    
    if dial > 99:
        dial -= 100

    if dial < 0:
        dial = 100 + dial
    print(dial)
    if dial == 0:
        count+=1



print("Answer", count)

