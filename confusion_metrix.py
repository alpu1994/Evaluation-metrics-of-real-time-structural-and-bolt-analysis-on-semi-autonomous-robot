import matplotlib.pyplot as plt
import numpy as np

# 創建數據
data = np.array([[90.0, 10.0],
                 [3.3, 96.7]])

labels = ["Bolt", "Background"]

# 設定字體
plt.rcParams['font.family'] = 'Times New Roman'

# 繪製混淆矩陣
fig, ax = plt.subplots(figsize=(8, 6))
cax = ax.matshow(data, cmap='Blues')

# 繪製顏色條
fig.colorbar(cax)

# 設定標籤
ax.set_xticks(np.arange(len(labels)))
ax.set_yticks(np.arange(len(labels)))
ax.set_xticklabels(labels)
ax.set_yticklabels(labels)

# 繪製格線
threshold = 50  # 設定一個閾值，超過此閾值的顏色為深色，字體顏色變為白色
for (i, j), val in np.ndenumerate(data):
    color = 'white' if val > threshold else 'black'
    ax.text(j, i, f'{val:.1f}%', ha='center', va='center', color=color, fontsize=16)

# 設定標題和標籤
ax.set_title('Low brightness', pad=20)
ax.xaxis.set_label_position('bottom')
ax.xaxis.tick_bottom()
ax.set_xlabel('Predicted')
ax.set_ylabel('Actual')

# 顯示圖表
plt.show()
