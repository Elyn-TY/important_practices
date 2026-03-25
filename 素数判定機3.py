from tqdm import tqdm
import math

x = int(input("何桁までの素数を探しますか:"))

start = 10 ** (x - 1)
end = 10**x - 1

N = end

# Trueのリスト作成
result = bytearray([1]) * (N + 1)
result[0] = result[1] = 0

pbar = tqdm(total=math.isqrt(N) - 1, unit="回")


# 篩
for t in range(2, math.isqrt(N) + 1):
    if result[t]:
        for n in range(t**2, N + 1, t):
            result[n] = 0
    pbar.update(1)
pbar.close()


# 抽出する素数の選択
y = int(input("""数える素数の範囲を指定してください

桁数で指定する場合は 1　
細かく指定する場合は 2
探した範囲すべてを指定する場合は 3
　をそれぞれ入力してください

入力:"""))

if y == 1:
    z = int(input("指定する桁数を入力してください:"))
    primes = [i for i in tqdm(range(10 ** (z - 1), 10**z)) if result[i]]
    print("指定した範囲の素数は" + str(len(primes)) + "個見つかりました")
    all = str(input("指定の範囲の素数をすべて表示しますか？ [y/n]:")).lower()
    if all == "y":
        print(primes)
        print("タスクが完了しました")
    else:
        print("タスクが完了しました")
elif y == 2:
    a = int(input("指定する範囲の最小値を入力してください:"))
    b = int(input("指定する範囲の最大値を入力してください:"))
    primes = [i for i in tqdm(range(a, b + 1)) if result[i]]
    print("指定した範囲の素数は" + str(len(primes)) + "個見つかりました")
    all = str(input("指定の範囲の素数をすべて表示しますか？ [y/n]:")).lower()
    if all == "y":
        print(primes)
        print("タスクが完了しました")
    else:
        print("タスクが完了しました")
else:
    primes = [i for i in tqdm(range(0, end + 1)) if result[i]]
    print("指定した範囲の素数は" + str(len(primes)) + "個見つかりました")
    all = str(input("指定の範囲の素数をすべて表示しますか？ [y/n]:")).lower()
    if all == "y":
        print(primes)
        print("タスクが完了しました")
    else:
        print("タスクが完了しました")
