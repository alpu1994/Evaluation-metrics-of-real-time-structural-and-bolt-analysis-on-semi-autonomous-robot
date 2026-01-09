import matplotlib.pyplot as plt
import re

# 讀取文本文件
file_path = 'D:/1研究/Li/影片圖片/yolov5結果/epoch_for_draw.txt'
with open(file_path, 'r') as file:
    lines = file.readlines()

# 提取 Epoch、Precision 和 Recall 值
epochs = []
precision = []
recall = []

for line in lines:
    if re.match(r'\s*\d+/\d+', line):
        epoch_match = re.search(r'(\d+)/\d+', line)
        if epoch_match:
            epochs.append(int(epoch_match.group(1)))
    elif "all" in line:
        metrics = re.findall(r'(\d+\.\d+)', line)
        if len(metrics) >= 2:
            precision.append(float(metrics[0]))
            recall.append(float(metrics[1]))

# 計算 F1-score
f1_score = [2 * (p * r) / (p + r) if (p + r) > 0 else 0 for p, r in zip(precision, recall)]

# 繪製數據
plt.figure(figsize=(10, 6))
plt.plot(epochs, f1_score, label='F1-score', color='#4682B4', linestyle='-')
plt.title('F1-Score', fontname='Times New Roman')
plt.xlabel('Epoch', fontname='Times New Roman')
plt.ylabel('Value', fontname='Times New Roman')
plt.legend()
plt.grid(True)
plt.xticks(fontname='Times New Roman')
plt.yticks(fontname='Times New Roman')
plt.show()