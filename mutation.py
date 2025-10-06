def mutate_string(s, i, c):
    return s[:i] + c + s[i+1:]


s = input()
i, c = input().split()
i = int(i)

print(mutate_string(s, i, c))
