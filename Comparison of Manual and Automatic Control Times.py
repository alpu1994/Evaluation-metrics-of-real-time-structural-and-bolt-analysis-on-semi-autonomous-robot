import matplotlib.pyplot as plt
import pandas as pd

# Data from the provided image
data = {
    "Area": ["A", "B", "C", "D"],
    "Automatic": [71, 66, 70, 71],
    "Manual": [188, 173, 187, 185]
}

df_control_times = pd.DataFrame(data)

# Plotting the data
fig, ax = plt.subplots(figsize=(10, 6))

# Bar width
bar_width = 0.35
index = range(len(df_control_times))

# Bar plot for Automatic and Manual control times
bar1 = ax.bar(index, df_control_times["Automatic"], bar_width, label='Automatic', color='#1f77b4')
bar2 = ax.bar([i + bar_width for i in index], df_control_times["Manual"], bar_width, label='Manual', color='#ff7f0e')

# Adding data labels
for bar in bar1:
    yval = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2.0, yval, f'{yval}', va='bottom', ha='center', fontsize=10, color='black')

for bar in bar2:
    yval = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2.0, yval, f'{yval}', va='bottom', ha='center', fontsize=10, color='black')

# Adding labels and title
ax.set_xlabel('Area', fontsize=12)
ax.set_ylabel('Time (sec)', fontsize=12)
ax.set_title('Comparison of Manual and Automatic Control Times', fontsize=14)
ax.set_xticks([i + bar_width / 2 for i in index])
ax.set_xticklabels(df_control_times["Area"], fontsize=12)
ax.legend()

# Enhancing the grid
ax.grid(True, linestyle='--', alpha=0.6)

# Removing top and right spines for a cleaner look
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('control_times_plot.png')
plt.show()
