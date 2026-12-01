import matplotlib.pyplot as plt

students = ["mitesh", "sidh", "raj", "amit"]
marks = [85, 90, 78, 88]

# line chart
plt.plot(students, marks)
plt.title("Line Chart")
plt.show()

# bar chart
plt.bar(students, marks)
plt.title("Bar Chart")
plt.show()

# histogram
plt.hist(marks)
plt.title("Histogram")
plt.show()

# pie chart
plt.pie(marks, labels=students)
plt.title("Pie Chart")
plt.show()
