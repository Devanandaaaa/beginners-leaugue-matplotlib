

import matplotlib.pyplot as plt


languages = ['Python', 'JavaScript', 'C++', 'Java', 'Go']
popularity = [90, 80, 70, 75, 60]


plt.figure(figsize=(8, 5))
plt.bar(languages, popularity, color=['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0'])


plt.title("Programming Language Popularity", fontsize=16)
plt.xlabel("Languages", fontsize=12)
plt.ylabel("Popularity Score", fontsize=12)


for i, value in enumerate(popularity):
    plt.text(i, value + 1, str(value), ha='center', fontsize=10)


plt.show()
