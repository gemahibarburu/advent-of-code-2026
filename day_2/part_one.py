import sys

lightMap = {"r": 1, "o":2, "y":3, "g": 4, "b":5, "v": 6}

def read(file) -> list:
    data = []
    with open("./day_2/"+ file) as f:
        for line in f.readlines():
            data.append([lightMap[x] for x in line.replace("\n","")])
    return data

def calculate_distance(program)->int:
    totalDist = 0
    print("Starting program "+"".join([list(lightMap.keys())[i-1] for i in program]))

    program = [1] + program

    for wp in range(1,len(program)):
        dist = program[wp] - program[wp-1]
        if dist <= 0:
            dist += 6
        # print("Move "+str(dist))
        totalDist += dist
    
    return totalDist


def main():
    data = read(sys.argv[1])
    # print(data)

    for i in range(0,len(data)):
        dist= calculate_distance(data[i])
        print("Distance of program "+str(i)+": "+str(dist))

    

if __name__ == "__main__":
    sys.exit(main()) 