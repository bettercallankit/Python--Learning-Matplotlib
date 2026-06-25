import matplotlib.pyplot as plt 

x = [2023, 2024, 2025, 2026]
y1 = [350, 372, 360, 521]
y2 = [100, 132, 121, 156]

linestyle1 = dict(marker= ".", markersize= 10, markerfacecolor = "#a52000", markeredgecolor = "000000",
           linestyle = "dotted", linewidth = "2", color = "000000")
linestyle2 = dict(marker= ".", markersize= 10, markerfacecolor = "#a52000", markeredgecolor = "000000",
           linestyle = "solid", linewidth = "2", color = "000000")

plt.plot (x, y2, **linestyle2)
plt.plot (x, y1, **linestyle1)

plt.show()