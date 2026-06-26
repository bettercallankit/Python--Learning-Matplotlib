import matplotlib.pyplot as plt

x1 = [0, 1, 2, 2, 4, 3, 5, 6, 8, 7]
y1 = [50, 52, 57, 62, 70, 66, 74, 80, 95, 91]

x2 = [0, 1, 2, 2, 4, 3, 5, 6, 8, 7]
y2 = [44, 48, 53, 59, 66, 61, 70, 73, 89, 82]

plt.scatter(x1, y1, color = "red", alpha = 0.6, label = "Grade 11")
plt.scatter(x2, y2, color = "magenta", alpha = 0.6, label = "Grade 12")

plt.title ("Grade vs Hours Studied", fontweight = "bold")
plt.xlabel ("Hours Studied", fontstyle = "italic")
plt.ylabel ("Grades", fontstyle = "italic")

plt.legend()

plt.show()