import sys

colors = ["r", "o", "y", "g", "b", "v"]

def read_barcode(file)->str:
    barcode = ""
    with open(file) as f:
        # for line in f:
        #     barcodes += [line.replace("\n","")]
        barcode = "".join([line.replace("\n","") for line in f.readlines()])
    return barcode

def calc_alternatives(bc)->list:
    alts = [""]
    next_alts = []
    for i in range(0, len(bc)):
        for alt in alts:
            if bc[i] == "?":
                next_alts = next_alts + [alt+x for x in colors]
            else:
                next_alts = next_alts + [alt+bc[i]]
        alts = next_alts
    return alts

def is_solution(bc,candidate):
    solution_flag = True
    for i in range(0,len(bc)):
        if bc[i] != candidate[i%len(candidate)] and bc[i] !="?":
            solution_flag = False
            break
    return solution_flag

def is_broken_solution(bc,candidate):
    solution_flag = True
    for i in range(0,len(bc)):
        if bc[i] != candidate[i%len(candidate)] and bc[i] !="?" and candidate[i%len(candidate)] != "?":
            solution_flag = False
            break
    return solution_flag
    
# def get_min_instr(bc,candidate, best_sol_len):
    
#     if is_solution(bc, candidate) and calc_min_instr(candidate)==len(candidate):
#         print("Solution found: "+candidate)
#         return candidate

#     if len(candidate)<len(bc):
#         next = bc[len(candidate)]
#         min_instr = None
#         if next == "?":
#             for color in colors:
#                 new_candidate = candidate + color
#                 if len(new_candidate) < best_sol_len:
#                     min_instr = get_min_instr(bc,candidate+color,best_sol_len)
#                     if min_instr is not None:
#                         best_sol_len = len(min_instr)
#         else:
#             new_candidate = candidate + next

#             if len(new_candidate) < best_sol_len :
#                 min_instr = get_min_instr(bc, candidate+next,best_sol_len)

#     return min_instr

def get_min_instr(bc):
    print("Barcode length: "+str(len(bc)))
    min_intr_damaged = calc_broken_min_instr(bc,[bc])
    print("Broken solution length: "+str(len(min_intr_damaged)))
    alts = calc_alternatives(min_intr_damaged)
    print("Number of alts to check: "+str(len(alts)))

    inst = alts[0]
    for alt in alts:
        if is_solution(bc,alt):
            inst = alt
            break
    
    return inst


def calc_broken_min_instr(bc, alts) -> str:
    min_inst = len(bc)
    inst = bc[0]

    for alt in alts:
        for n in range(1,min_inst):
            if is_broken_solution(bc,alt[:n]) and len(set(alt[:n]))>1:
                min_inst = n
                inst = alt[:n]
                break
    return inst


def main():
    file = sys.argv[1]
    bc = read_barcode(file)
    # print(bc)

    min_inst = get_min_instr(bc)
    if min_inst is not None:
        print("Minimum instr: "+str(len(min_inst)))
    # print("Total instructions: "+str(min_inst))


if __name__ == "__main__":
    sys.exit(main())