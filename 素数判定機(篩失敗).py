from tqdm import tqdm
import math

# 探す範囲の自然数すべてのリストを作る
x = int(input("素数を探す桁数を入力:"))
lst = list(range(10 ** (x - 1), 10**x))

t = 2
result = [True] * int(len(lst))
pbar = tqdm(total=math.isqrt(10**x - 1), leave=True, unit="回")


# エラトステネスの篩にかけて素数を探す
while t**2 <= (10**x - 1):
    result = [n for n in result if n % t != 0 or n == t]
    pbar.update(1)
    t += 1
pbar.close()

# 結果の表示
print(str(x) + "桁の素数は" + str(len(result)) + "個見つかりました。")


# 結果を列挙するか問う
y = str(input("見つかった素数をすべて表示しますか？ [y/n] :"))
if y.lower() == "y":
    print(result)
    print("タスクが完了しました")
else:
    print("タスクが完了しました")
