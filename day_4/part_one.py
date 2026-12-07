import sys

colors = ["r", "o", "y", "g", "b", "v"]

def read_barcodes(file)->list:
    barcodes = []
    with open(file) as f:
        for line in f:
            barcodes += [line.replace("\n","")]
    return barcodes

def calc_alternatives(bc,alt)->list:
    alts = []
    if len(alt) == len(bc):
        return [alt]

    pos = len(alt)
    alt_parts = []
    if bc[pos] == "?":
        alt_parts = [alt+x for x in colors]
    else:
        alt_parts = [alt+bc[pos]]

    for alt_part in alt_parts:
        alts = alts + calc_alternatives(bc, alt_part)
    return alts

    


def calc_min_instr(bc) -> int:
    min_inst = len(bc)
    alts = calc_alternatives(bc,"")
    # print("All possibilities:")
    # print("\n".join(alts))

    for alt in alts:
        for n in range(1,min_inst):
            if alt == (alt[:n]*len(alt))[:len(alt)]:
                min_inst = n
                break
    return min_inst


def main():
    file = sys.argv[1]
    barcodes = read_barcodes(file)
    # print(barcodes)

    total_n = 0
    for bc in barcodes:
        # print("Starting barcode: "+bc)
        min_inst = calc_min_instr(bc)
        # print("Minimum instr: "+str(min_inst))
        total_n += min_inst
    print("Total instructions: "+str(total_n))


if __name__ == "__main__":
    sys.exit(main())