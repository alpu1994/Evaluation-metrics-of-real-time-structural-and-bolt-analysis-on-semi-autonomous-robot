import matplotlib.pyplot as plt

# 讀取文件
file_path = 'D:/1研究/Li/影片圖片/yolov5結果/epoch_for_draw.txt'  # 替換成您的文件路徑
with open(file_path, 'r') as file:
    lines = file.readlines()

# 提取數據
epochs = []
box_loss = []
obj_loss = []

for line in lines:
    if 'box_loss' in line and 'obj_loss' in line:
        continue
    parts = line.split()
    if len(parts) >= 4 and parts[0][0].isdigit():
        epochs.append(int(parts[0].split('/')[0]))
        box_loss.append(float(parts[2]))
        obj_loss.append(float(parts[3]))

# 繪圖
plt.figure(figsize=(10, 6))
plt.plot(epochs, box_loss, label='Train/box_loss', color='dodgerblue')
plt.plot(epochs, obj_loss, label='Train/obj_loss', color='lightcoral')
plt.xlabel('Epoch', fontname='Times New Roman')
plt.ylabel('Loss', fontname='Times New Roman')
plt.title('Loss curve', fontname='Times New Roman')
plt.legend()
plt.grid(True)
plt.xticks(fontname='Times New Roman')
plt.yticks(fontname='Times New Roman')
plt.show()