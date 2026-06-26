import matplotlib.pyplot as plt

x = ["cars", "bikes", "scooters", "bicycles", "vans"]
y = [33, 45, 36, 290, 5]

plt.bar(x, y)

plt.title ("Vehicle count in campus", fontweight= "bold")
plt.xlabel ("Vehicle Types", fontstyle= "italic")
plt.ylabel ("Count", fontstyle = "italic")

plt.show()
