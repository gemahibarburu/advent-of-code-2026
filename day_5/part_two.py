import sys
import time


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


# def is_loop(seq, display, sol):
#     rep_seq = [x for x in sol if len(x[0])>0 and x[0][len(x[0])-1]==seq[len(seq)-1] and x[1]==display]
#     return len(rep_seq)>0

def already_seen(display, sol):
    rep_seq = [x for x in sol if x[1]==display]
    return len(rep_seq)>0


def is_zero_operation(next_display,b)->bool:
    return next_display != 0 or not (
                "*" in b 
                or "bksp" in b 
                or "oct" in b 
                or "/" in b 
                or ("->" in b and b[1] !=str(0))
                )


# def find_next_number(current_seq: list, current_displ:int, data: list, current_sol:list):
#     for b in data:
#         next_display = press_button(b,current_displ)
#         next_seq = current_seq + [b]
#         if is_loop(next_seq,next_display,current_sol):
#                     return
#         if len(str(next_display))<=4:
#             print("Appending: "+str((next_seq,next_display)))
#             time.sleep(2)
#             current_sol.append((next_seq,next_display))
#             find_next_number(next_seq,next_display,data,current_sol)
            


def main():
    file = sys.argv[1]
    data = read_data(file)
    # print(data)


    # sol = []
    # find_next_number([],0, data, sol)

    sol = [([],0)]
    prev_length = -1

    while len(sol) > prev_length:
        new_sol = []
        for (seq,displ) in sol:
            for b in data:
                next_seq = seq + [b]
                next_displ = press_button(b,displ)
                if len(str(next_displ)) <= 4 and not already_seen(next_displ, sol):
                    new_sol.append((next_seq,next_displ))
        prev_length = len(sol)
        sol = sol + new_sol
        print("Current solution: "+str(sum(set([x[1] for x in sol]))))


    # print(sol)
    print("The sum of all distinct numbers is: "+str(sum(set([x[1] for x in sol]))))


if __name__ == "__main__":
    sys.exit(main())