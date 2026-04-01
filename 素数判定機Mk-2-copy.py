from tqdm import tqdm


def prime_judge(x):

    N = 10 ** (x - 1)
    n = N
    t = 2
    a = 0
    result = []
    pbar = tqdm(total=(10**x - 1) - n)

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
    return result


x = prime_judge(int(input("素数を探す桁数を入力してください:")))
print(x)
print("素数は" + str(len(x)) + "個見つかりました")
