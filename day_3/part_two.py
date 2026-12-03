import sys

def read_grid(file):
    grid = ""
    with open(file) as f:
        grid = f.readlines()
    return grid

def get_points(grid):
    points = []
    for x in range(0,len(grid)):
        for y in range(0, len(grid[x])):
            if grid[x][y] == "#":
                points.append((x,y))
    return points

def count_squares(points):
    sq_count = 0
    max_x, max_y = (max([x for (x,y) in points]), max([y for (x,y) in points]))

    for d in range(1,min([max_x,max_y])+1):
        t=[]
        t.append([(x-d,y) for (x,y) in points if x-d>=0])
        t.append([(x,y-d) for (x,y) in points if y-d>=0])
        t.append([(x-d,y-d) for (x,y) in points if x-d>=0 and y-d>=0])
        sq_points = [(x,y) for (x,y) in points if (x,y) in t[0] and (x,y) in t[1] and (x,y) in t[2]]
        # if len(sq_points)>0:
        #     print("Square points found: "+str(sq_points))
        sq_count += len(sq_points)

    return sq_count


def count_rot_squares(points):
    sq_count = 0
    possible_dist = set([abs(pA[0]-pB[0])+abs(pA[1]-pB[1]) for pA in points for pB in points if pA is not pB if pA is not pB])

    for d in possible_dist:
        for rot in range(0,d):
            t=[[(x,y-rot) for (x,y) in points]]
            t.append([(x-rot,y-d) for (x,y) in points if y-d>=0])
            t.append([(x+rot-d,y) for (x,y) in points if x+rot-d>=0])
            t.append([(x-d,y+rot-d) for (x,y) in points if x-d>=0 and y+rot-d>=0])
            sq_points = [(x,y+rot) for (x,y) in t[0] if (x,y) in t[1] and (x,y) in t[2] and (x,y) in t[3]]
            # if len(sq_points)>0:
            #     print("Square points found: "+str(sq_points))
            sq_count += len(sq_points)

    return sq_count

def main():
    file = sys.argv[1]
    grid = read_grid(file)
    # print("".join(grid))

    points = get_points(grid)
    # print("Points: "+str(points))

    sq_count = count_rot_squares(points)
    print("The grid has a total of "+str(sq_count)+" squares.")


if __name__ == "__main__":
    sys.exit(main())