import matplotlib.pyplot as plt

# Extract data from the text file
file_path = 'D:/1研究/Li/敲擊辨識/epoch_Chen.txt'  # 替換成您的文件路徑

epochs = []
train_loss = []
val_loss = []

with open(file_path, 'r') as file:
    for line in file:
        if "Epoch" in line:
            try:
                epoch_num = int(line.split('/')[0].split()[-1])
            except (IndexError, ValueError) as e:
                print(f"Skipping line due to parsing error: {line}")
                print(f"Error details: {e}")
                continue
        if "loss:" in line:
            try:
                parts = line.split()
                train_loss_value = float(parts[parts.index('loss:') + 1])
                val_loss_value = float(parts[parts.index('val_loss:') + 1])
                
                epochs.append(epoch_num)
                train_loss.append(train_loss_value)
                val_loss.append(val_loss_value)
            except (IndexError, ValueError) as e:
                print(f"Skipping line due to parsing error: {line}")
                print(f"Error details: {e}")
                continue

# Plot the Loss Curve
plt.figure(figsize=(12, 6))
plt.plot(epochs, train_loss, label='Train Loss', color='#4682B4')  # Slightly desaturated blue
plt.plot(epochs, val_loss, label='Validation Loss', color='#B47846')  # Slightly desaturated orange
plt.title('Loss Curve', fontname='Times New Roman')
plt.xlabel('Epoch', fontname='Times New Roman')
plt.ylabel('Loss', fontname='Times New Roman')
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save the plot
plt.savefig('loss_curve_times_new_roman.png')
plt.show()
