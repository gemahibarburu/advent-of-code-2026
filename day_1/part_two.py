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

def calculate_min3(freq):
    min_3 = []
    while len(min_3) < 3:
        new_freq = freq.copy()
        min_count = min(freq.values())
        for k,v in freq.items():
            if v == min_count:
                min_3.append(k)
                del new_freq[k]
        freq = new_freq
    return min_3[:3]


def main() -> int:
    data = read(sys.argv[1])
    # print(data)

    freq = calculate_frequency(data)
    # print(freq)

    min_3 = calculate_min3(freq)
    # print(min_3)

    print("Result: "+ str(min_3[0] * min_3[1] * min_3[2]))

if __name__ == "__main__":
    sys.exit(main())