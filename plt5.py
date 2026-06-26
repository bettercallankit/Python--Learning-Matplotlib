import matplotlib.pyplot as plt

x = ["1st Year", "2nd Year", "3rd Year", "4th Year", "5th Year"]
y = [512, 501, 450, 460, 390]
col = ["red", "green", "blue", "yellow", "purple"]

plt.pie(y, labels = x, colors = col, explode = [0, 0, 0, 0, 0.2],
         shadow = True, autopct= "%1.1f%%")

plt.show()