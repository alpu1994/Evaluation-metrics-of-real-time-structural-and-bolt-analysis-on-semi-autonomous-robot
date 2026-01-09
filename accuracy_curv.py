import matplotlib.pyplot as plt

# Extract data from the text file
file_path = 'D:/1研究/Li/敲擊辨識/epoch_Chen.txt'  # 替換成您的文件路徑

epochs = []
train_acc = []
val_acc = []

with open(file_path, 'r') as file:
    for line in file:
        if "Epoch" in line:
            try:
                epoch_num = int(line.split('/')[0].split()[-1])
            except (IndexError, ValueError) as e:
                print(f"Skipping line due to parsing error: {line}")
                print(f"Error details: {e}")
                continue
        if "accuracy:" in line:
            try:
                parts = line.split()
                train_accuracy = float(parts[parts.index('accuracy:') + 1])
                val_accuracy = float(parts[parts.index('val_accuracy:') + 1])
                
                epochs.append(epoch_num)
                train_acc.append(train_accuracy)
                val_acc.append(val_accuracy)
            except (IndexError, ValueError) as e:
                print(f"Skipping line due to parsing error: {line}")
                print(f"Error details: {e}")
                continue

# Plot the Accuracy Curve
plt.figure(figsize=(12, 6))
plt.plot(epochs, train_acc, label='Train Accuracy', color='#4682B4')  # Slightly desaturated blue
plt.plot(epochs, val_acc, label='Validation Accuracy', color='#B47846')  # Slightly desaturated orange
plt.title('Accuracy Curve', fontname='Times New Roman')
plt.xlabel('Epoch', fontname='Times New Roman')
plt.ylabel('Accuracy', fontname='Times New Roman')
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save the plot
plt.savefig('accuracy_curve_times_new_roman.png')
plt.show()