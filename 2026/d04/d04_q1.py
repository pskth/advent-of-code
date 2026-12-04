
def isFine(comp, s, cur):
    comp = list(comp)

    for i in range(len(s)):
        pos = i % cur

        if s[i] == '?':
            continue

        if comp[pos] == '?':
            comp[pos] = s[i]

        elif comp[pos] != s[i]:
            return False

    return True


with open("./input.txt", "r") as f:
    res = 0

    for line in f:
        s = line.strip()

        if not s:
            continue

        cur = 1

        while cur <= len(s):
            comp = s[:cur]

            if isFine(comp, s, cur):
                break

            cur += 1

        res += cur

    print(res)
