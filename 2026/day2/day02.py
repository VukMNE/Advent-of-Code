base_string = "roygbv"

def calc_distances(current_letter, next_waypoint):
    current_i = base_string.index(current_letter)
    next_i = base_string.index(next_waypoint)
    if current_i == next_i:
        return len(base_string)
    elif current_i < next_i:
        return  next_i - current_i
    elif current_i > next_i:
        return (len(base_string) - current_i - 1) + next_i + 1


program_instructions = ""
with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        program_instructions += line.strip()

i = 0
total_travel_distance = 0
current_waypoint = "r"
while i < len(program_instructions):
    # print("Moving from " + current_waypoint + " to " + program_instructions[i])
    d = calc_distances(current_waypoint, program_instructions[i])
    # print("Calculated distance: " + str(d) )
    total_travel_distance += d
    current_waypoint = program_instructions[i]
    i = i + 1

print("Total travel distance:")
print(total_travel_distance)