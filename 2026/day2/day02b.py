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

# we need to change the way we move from one instruction to the next.
# we don't simply move to the next one.
# What we should do is at each step, compute distances for all remianing instructions, and then chose the instruction
# which guarantees as to travel furthest at that moment. After we chosen that instruction, we need to rearrange instructions string
# and replace positions of the next instruction and the chosen one

i = 0
total_travel_distance = 0
current_waypoint = "r"
while i < len(program_instructions):
    # print("Moving from " + current_waypoint + " to " + program_instructions[i])
    distances = list()
    j = i
    while j < len(program_instructions):
        distances.append({"ind": j, "distance": calc_distances(current_waypoint, program_instructions[j])})
        j += 1
    distances.sort(key=lambda x: x["distance"], reverse=True)
    furthest_instruction = distances[0]
    d = furthest_instruction["distance"]
    # print("Calculated distance: " + str(d) )
    total_travel_distance += d

    # switch positions (actually move the furthest option in front of the next one)
    program_instructions = program_instructions[:i] + program_instructions[furthest_instruction["ind"]] \
                           + program_instructions[i:furthest_instruction["ind"]] + program_instructions[furthest_instruction["ind"]+1:]
    current_waypoint = program_instructions[i]
    i = i + 1

print("Total travel distance:")
print(total_travel_distance)