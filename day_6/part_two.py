import sys

def read_data(file)-> list:
    data = []
    with open(file) as f:
        for l in f.readlines():
            light, cons = l.split("\n")[0].split("-")
            data.append([light,cons.split(",")])
    return data

def add_connection(cons_dict, light_id, cons):
    if light_id not in cons_dict.keys():
        cons_dict[light_id] = cons
    else:
        cons_dict[light_id] = cons_dict[light_id] +  cons


def get_all_connections(data)->dict:
    all_connections = dict()
    for x in data:
        add_connection(all_connections,x[0],x[1])
        for con in x[1]:
            add_connection(all_connections,con,[x[0]])
    return all_connections

def is_corner(p,cons):
    return len(cons[p])==2

def is_border(p,cons):
    return len(cons[p])==3

def is_inside(p,cons):
    return len(cons[p])==4

def get_corners(cons)-> list:
    return [k for (k,v) in cons.items() if len(v)==2]

def map_grid(cons, corners):
    grid = dict()

    first_p_corner = corners[0]
    grid[first_p_corner] = (0,0)

    next_l =cons[first_p_corner][0]
    next_l_coords = (0,1)
    grid[next_l] = next_l_coords

    # Fill border line
    while is_border(next_l,cons):
        following_light_found = False
        for next_con in cons[next_l]:
            if next_con not in grid.keys() and not is_inside(next_con,cons):
                next_l = next_con
                next_l_coords = (0,next_l_coords[1]+1)
                grid[next_l] = next_l_coords
                following_light_found = True
        if not following_light_found:
            break

    # Now let's fill line by line
    line = list(grid.keys())
    coord_y = 0
    while len([c for c in corners if c in grid.keys()])<4:
        next_line = []
        coord_y += 1
        for light in line:
            for con in cons[light]:
                if con not in grid.keys():
                    grid[con] = (coord_y, grid[light][1])
                    next_line.append(con)
        line = next_line
        # print("Current grid: ")
        # print(grid)
    return grid


def flip(grid,middle_coord):
    for light in grid.keys():
        grid[light]= (
            int(2*middle_coord - grid[light][0]),
            grid[light][1]
        )
    return

def rotate(grid,middle_coord):
    for light in grid.keys():
        grid[light] = (
            grid[light][1],
            int(2*middle_coord - grid[light][0])
        )
    

def drag(grid,offset):
    for light in grid.keys():
        grid[light] = (
            int(grid[light][0]+offset[0]),
            int(grid[light][1]+offset[1])
        )
    return

def orientate_grid(grid,middle_coord):
    ref_points = {"1":(47,30),"2": (29,59), "3": (56,35)}
    # ref_points = {"1":(11,20),"2": (10,22), "3": (12,20)}

    # Find the right flip: coord y of "1" must be less than "2" and "3"
    while grid["1"][0]>grid["3"][0] or grid["1"][1]>grid["3"][1]:
        for light in ["1", "2", "3"]:
                print("Coords of light "+ light+": "+str(grid[light]))
        flip(grid, middle_coord)
            # Find right rotation: coord x of "1" must be between "2" and "3"
        while grid["1"][0]<grid["2"][0] or grid["1"][1]>grid["2"][1]:
            # for light in ["1", "2", "3"]:
            #     print("Coords of light "+ light+": "+str(grid[light]))
            rotate(grid,middle_coord)


    # Finally, place the grid at the right location
    offset = (ref_points["1"][0]-grid["1"][0], ref_points["1"][1]-grid["1"][1])
    drag(grid,offset)
    for light in ["1", "2", "3"]:
        print("Coords of light "+ light+": "+str(grid[light]))


def main():
    file = sys.argv[1]
    data = read_data(file)
    # print("Data")
    # print(data)

    all_connections = get_all_connections(data)
    # print("All connections")
    # print(all_connections)

    corners = get_corners(all_connections)
    # print("Corners")
    # print(corners)

    grid = map_grid(all_connections,corners)
    # print("Number of lights: "+str(len(all_connections.keys())))
    # print("Number of grid poins: "+str(len(grid.keys())))

    middle_coord = max([x[0] for x in grid.values()])/2
    print("Light in the middle of the grid: "+str([x for x in grid.keys() if grid[x]==(middle_coord,middle_coord)]))

    orientate_grid(grid,middle_coord)
    print("Coordinates of the light 2026: "+str(grid["2026"]))
    # print("Coordinates of the light 2026: "+str(grid["7"]))


if __name__ == "__main__":
    sys.exit(main())