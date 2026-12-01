import sys

def read(file):
    data = []
    with open("./day_1/" + file) as f:
        for x in f:
            data.append(int(x))
    return data


def calculate_frequency(data):
    freq = dict()
    for n in data:
        if n in freq.keys():
            freq[n] = freq[n] + 1
        else:
            freq[n] = 1
    return freq

def calculate_top3(freq):
    top_3 = []
    while len(top_3) < 3:
        new_freq = freq.copy()
        max_count = max(freq.values())
        for k,v in freq.items():
            if v == max_count:
                top_3.append(k)
                del new_freq[k]
        freq = new_freq
    return top_3[:3]


def main() -> int:
    data = read(sys.argv[1])
    # print(data)

    freq = calculate_frequency(data)
    # print(freq)

    top_3 = calculate_top3(freq)
    # print(top_3)

    print("Result: "+ str(top_3[0] * top_3[1] * top_3[2]))

if __name__ == "__main__":
    sys.exit(main())