import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# Function to draw a box with text
def draw_box(ax, x, y, width, height, text, color, fontsize=12):
    box = FancyBboxPatch((x, y), width, height, boxstyle="round,pad=0.3", linewidth=1, edgecolor=color, facecolor=color, alpha=0.6)
    ax.add_patch(box)
    ax.text(x + width / 2, y + height / 2, text, ha='center', va='center', fontsize=fontsize, fontname='Times New Roman', color='white')

# Create a figure
fig, ax = plt.subplots(figsize=(14, 10))
ax.set_xlim(0, 10)
ax.set_ylim(-3, 14)
ax.axis('off')

# Colors
color_dict = {
    "Images": "#4682B4",    # Light desaturated blue
    "Conv": "#FF8C00",      # Light desaturated orange
    "C3": "#4682B4",        # Light desaturated blue
    "Concat": "#FF6347",    # Light desaturated red
    "Upsample": "#32CD32",  # Light desaturated green
    "Detect": "#DAA520"     # Light desaturated yellow
}

# Backbone
draw_box(ax, 1, 13, 2, 1, "Images\n[1,3,640,640]", color_dict["Images"])
draw_box(ax, 1, 11.5, 2, 1, "Conv\n[32,320,320]", color_dict["Conv"])
draw_box(ax, 1, 10, 2, 1, "Conv\n[64,160,160]", color_dict["Conv"])
draw_box(ax, 1, 8.5, 2, 1, "C3\n[64,160,160]", color_dict["C3"])
draw_box(ax, 1, 7, 2, 1, "Conv\n[128,80,80]", color_dict["Conv"])
draw_box(ax, 1, 5.5, 2, 1, "C3\n[128,80,80]", color_dict["C3"])
draw_box(ax, 1, 4, 2, 1, "Conv\n[256,40,40]", color_dict["Conv"])
draw_box(ax, 1, 2.5, 2, 1, "C3\n[256,40,40]", color_dict["C3"])
draw_box(ax, 1, 1, 2, 1, "Conv\n[512,20,20]", color_dict["Conv"])
draw_box(ax, 1, -0.5, 2, 1, "C3\n[512,20,20]", color_dict["C3"])
draw_box(ax, 1, -2, 2, 1, "SPPF\n[512,20,20]", color_dict["C3"])

# Neck
draw_box(ax, 4, 7, 2, 1, "Concat\n[256,80,80]", color_dict["Concat"])
draw_box(ax, 4, 5.5, 2, 1, "Upsample\n[128,80,80]", color_dict["Upsample"])
draw_box(ax, 4, 4, 2, 1, "Conv\n[128,40,40]", color_dict["Conv"])
draw_box(ax, 4, 2.5, 2, 1, "C3\n[256,40,40]", color_dict["C3"])
draw_box(ax, 4, 1, 2, 1, "Concat\n[512,40,40]", color_dict["Concat"])
draw_box(ax, 4, -0.5, 2, 1, "Upsample\n[256,40,40]", color_dict["Upsample"])
draw_box(ax, 4, -2, 2, 1, "Conv\n[256,20,20]", color_dict["Conv"])

# Head
draw_box(ax, 7, 4, 2, 1, "Detect\nOutput:\n[1,3,80,85]", color_dict["Detect"])
draw_box(ax, 7, 2.5, 2, 1, "Detect\nOutput:\n[1,3,40,85]", color_dict["Detect"])
draw_box(ax, 7, 1, 2, 1, "Detect\nOutput:\n[1,3,20,85]", color_dict["Detect"])

# Add titles
ax.text(2, 14, "backbone", ha='center', va='center', fontsize=14, fontweight='bold', fontname='Times New Roman', color=color_dict["Images"])
ax.text(5, 14, "neck", ha='center', va='center', fontsize=14, fontweight='bold', fontname='Times New Roman', color=color_dict["Concat"])
ax.text(8, 14, "head", ha='center', va='center', fontsize=14, fontweight='bold', fontname='Times New Roman', color=color_dict["Detect"])

# Save the plot
plt.savefig('architecture_diagram.png', dpi=300)
plt.show()