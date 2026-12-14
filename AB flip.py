t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    i = s.find("A")
    j = s.rfind("B")
    if i == -1 or j == -1:
        print(0)
    elif i > j:
        print(0)
    else:
        print(j-i)
