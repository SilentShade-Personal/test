import matplotlib.pyplot as plt

# Данные
categories = ['Christianity', 'Islam', 'Hinduism', 'Sikhism', 'Judaism', 'Buddhism', 'Other religions', 'No religion', 'Religion is not specified']
percentages = [46.53, 5.97, 1.59, 0.79, 0.41, 0.43, 0.58, 37.75, 5.91]

# Создание круговой диаграммы
plt.figure(figsize=(10, 7))
plt.pie(percentages, labels=categories, autopct='%1.2f%%', startangle=140)
plt.title('Распределение основных религий')
plt.axis('equal')  # Сделать круг более круглым
plt.show()
input()