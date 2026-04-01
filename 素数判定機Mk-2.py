from tqdm import tqdm

x = int(input("素数を探す桁数を入力:"))
N = 10 ** (x - 1)
n = N
t = 2
a = 0
result = []
pbar = tqdm(total=10**x - 1 - n, leave=True, unit="回")
while n < 10**x - 1:
    while a == 0:
        if t**2 > n:
            a = 2
        elif n % t == 0:
            a = 1
        else:
            t += 1
    t = 2
    if a == 1:
        a = 0
    else:
        a = 0
        result.append(n)
    pbar.update(1)
    n += 1
pbar.close()
print("素数の数：" + str(len(result)))
y = str(input("見つけた素数をすべて表示しますか？[y/n]:")).lower()

if y == "y":
    print(result)
    print("タスク完了")
else:
    print("タスク完了")
