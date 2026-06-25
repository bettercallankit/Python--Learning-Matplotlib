import matplotlib.pyplot as plt 


x = [2023, 2024, 2025, 2026]
y1 = [350, 372, 360, 521]
y2 = [100, 132, 121, 156]


linestyle1 = dict(marker= ".", markersize= 15, markerfacecolor = "#a52000", markeredgecolor = "000000",
           linestyle = "dotted", linewidth = "2", color = "000000")
linestyle2 = dict(marker= ".", markersize= 10, markerfacecolor = "#a52000", markeredgecolor = "000000",
           linestyle = "solid", linewidth = "2", color = "000000")


plt.title ("Class Size", family = "Arial", fontsize = "20", 
           fontweight = "bold", fontstyle = "italic",
            color = "#273a97")

plt.xlabel ("S t u d e n t s", family = "Arial", fontsize = "10", 
           fontweight = "bold", fontstyle = "normal",
            color = "#0400F0")
plt.ylabel ("Y e a r", family = "Arial", fontsize = "10", 
           fontweight = "bold", fontstyle = "normal",
            color = "#0400F0")

plt.plot (x, y2, **linestyle2)
plt.plot (x, y1, **linestyle1)

plt.grid (color = "#a6a6a6")

plt.xticks(x)

plt.show ()
