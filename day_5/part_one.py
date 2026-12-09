import sys


def ra(n,a)->int:
    if n == 0:
        return a
    else:
        return int(str(n)+str(a))
def mult(n,a)->int:
    return n*a

def div(n,a)->int:
    # print("Dividing "+ str(n)+" by "+str(a))
    return int((n-n%a)/a)

def repl(n,a,b)->int:
    return int(str(n).replace(str(a),str(b)))

def oct(n)-> int:
    p = 0
    for x in range(0,100):
        if 8**x>n:
            p = x-1
            break
    sol = 0
    rest = n
    while p>=0:
        sol += div(rest,8**p)*(10**p)
        rest = rest%8**p
        p = p-1
    return int(sol)

def bksp(n)->int:
    displ = str(n)
    if len(displ) == 1:
        return 0
    else:
        return int(displ[:len(displ)-1])


def read_data(file):
    with open(file) as f:
        return f.readline().split(" ")

def press_button(button,display)->int:
    if "bksp" in button:
        return bksp(display)
    elif "oct" in button:
        return oct(display)
    elif "->" in button:
        a = int(button[1])
        b = int(button[4])
        return repl(display,a,b)
    elif "/" in button:
        return div(display,int(button[2]))
    elif "*" in button:
        return mult(display,int(button[2]))
    else:
        return ra(display,int(button[1]))

def get_all_combinations(data)->list:
    all_comb = []
    for b1 in data:
        all_comb.append([b1])
        for b2 in data:
            all_comb.append([b1,b2])
            for b3 in data:
                all_comb.append([b1,b2,b3])
    return all_comb


def main():
    file = sys.argv[1]
    data = read_data(file)
    # print(data)

    combinations = get_all_combinations(data)
    # print(combinations)

    sol = dict()
    for comb in combinations:
        display = 0
        # print("Calculating comb: "+" ".join(comb))
        for b in comb:
            display = press_button(b,display)
            # print(display)
        if display not in sol:
            sol[display] = comb

    # print(sol)
    print("The sum of all distinct numbers is: "+str(sum(sol.keys())))


if __name__ == "__main__":
    sys.exit(main())