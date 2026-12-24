X, N, M = map(int, input().split())

total_money = X + M

if total_money >= N:
    print("YES")
else:
    print("NO")