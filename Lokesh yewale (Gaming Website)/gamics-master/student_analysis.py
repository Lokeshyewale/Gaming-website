import pandas as pd, numpy as np, matplotlib.pyplot as plt

# DataFrame
d = {'Name':['Ajay','Ravi','Sneha','Priya','Karan'],
     'Age':[22,25,21,23,24],
     'Marks':[85,78,92,74,88],
     'City':['Pune','Mumbai','Nashik','Nagpur','Pune']}
df = pd.DataFrame(d)

# Analytics
print(df, "\n\nStats:\n", df.describe())
print("Avg:", df.Marks.mean(), "Max:", df.Marks.max(), "Min:", df.Marks.min())
print("\nPune Students:\n", df[df.City=='Pune'])

# Grade
df['Grade'] = np.where(df.Marks>=85,'A','B')
print("\nWith Grades:\n", df)

# Charts
plt.bar(df.Name, df.Marks, color='teal'); plt.title('Marks'); plt.show()
plt.pie(df.City.value_counts(), labels=df.City.value_counts().index, autopct='%1.1f%%'); plt.show()
plt.plot(df.Name, df.Age, 'o-', color='orange'); plt.title('Age'); plt.show()