# 各定数・変数の設定
x = int(input("素数であることを確認したい数字を入力してください:"))
n = 0
t = 2
outcome = []


# ｘについて１からｘまでの数字が約数であるか一つずつ確認
for i in range(x):
    if t > x:
        break
    elif t == x:
        t += 1
    else:
        if x % t == 0:
            outcome.append(t)
            t += 1
        else:
            t += 1


# 結果の表示
if len(outcome) == 0:
    print("この数字は素数です")
else:
    print(
        """この数字は素数ではありません
以下は約数
"""
        + "1, "
        + ", ".join(map(str, outcome))
        + ", "
        + str(x)
        + """
約数の数:"""
        + str(len(outcome) + 2)
    )
