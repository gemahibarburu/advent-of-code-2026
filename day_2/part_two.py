import sys

lightMap = {"r": 1, "o":2, "y":3, "g": 4, "b":5, "v": 6}

allDist =  [[lightMap[x] - lightMap[y] for x in lightMap.keys()] for y in lightMap.keys()]
allDist = [[x if x >0 else x + 6 for x in y] for y in allDist]

def read(file) -> list:
    data = []
    with open("./day_2/"+ file) as f:
        for line in f.readlines():
            data.append([lightMap[x] for x in line.replace("\n","")])
    return data

def calculate_distance(program)->int:
    totalDist = 0

    program = [1] + program

    for wp in range(1,len(program)):
        dist = program[wp] - program[wp-1]
        if dist <= 0:
            dist += 6
        # print("Move "+str(dist))
        totalDist += dist
    
    return totalDist

def get_lights(program) -> str:
    return "".join([list(lightMap.keys())[i-1] for i in program])

def rearrange(program) -> list:
    new_program = []
    pos = 1
    # print(get_lights(program))
    while len(program) > 0:
        next_dists = [allDist[pos-1][x-1] for x in program]
        next_pos = program [next_dists.index(max(next_dists))]
        # print("Next pos: "+str(get_lights([next_pos]))+"; Distance of "+str(max(next_dists)))
        pos = next_pos
        new_program += [next_pos]
        program.remove(pos)

    # print("Rearranged program: "+get_lights(new_program))
    return new_program

def main():
    data = read(sys.argv[1])
    # print(data)

    for i in range(0,len(data)):
        print("Starting program "+str(i))
        furthest_program = rearrange(data[i])
        dist= calculate_distance(furthest_program)
        print("Distance of program "+str(i)+": "+str(dist))

    

if __name__ == "__main__":
    sys.exit(main()) 