from io import BytesIO
import numpy as np
import math
import matplotlib.pyplot as plt
import mpl_toolkits.mplot3d.axes3d as axes
from PIL import Image
from pathlib import Path

plt.rcParams["font.size"] = 11


w = 5000


fig = plt.figure()
x = np.linspace(0, 10000, 200)
y = np.linspace(1, 5, 200)


x, y = np.meshgrid(x, y)


ax = fig.add_subplot(1, 1, 1, projection="3d")


z1 = (
    (51000000 * x * 2 + 40000 * 1000 * w) * 0.14 + w * 1000 * 24 * 365 * y * 0.05 * 3.0
) / (w * 1000 * 24 * 365 * y * 0.95)


z2 = (
    (84000000 * x * 2 + 21000 * 1000 * w) * 0.12 + w * 1000 * 24 * 365 * y * 0.06 * 3.0
) / (w * 1000 * 24 * 365 * y * 0.94)


ax.plot_surface(x, y, z1, color="blue")
ax.plot_surface(x, y, z2, color="red")


# idx = np.argwhere(np.sign(z1-z2) == 0)  #z1ーz2=0の解を求めることによって交点のインデックスを求める
# plt.plot(x[idx],y[idx], color="green")  #求めた交点のインデックスを代入して平面上にプロット
# この式では2次元平面の交点までしか扱えない


ax.set_xlabel(r"$x = Distance [km]$")
ax.set_ylabel(r"$y = Period [years]$")
ax.set_zlabel(r"$z = Simulated Cost  [yen/kWh]$")


t = 0
root = Path(
    r"C:\Users\tyont\Downloads\drive-download-20241127T085437Z-001\Simulated_graph"
)


for i in range(100):

    ax.view_init(elev=10, azim=45 + t * np.pi)

    plt.savefig(str("b" + str(t) + ".png"))
    plt.close

    t = t + 1
print("complete")
