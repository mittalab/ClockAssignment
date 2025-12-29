import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from datetime import datetime, timedelta
import random
import os
# Set random seed for reproducibility
random.seed(42)

def draw_clock(ax, hours, minutes, title=""):
    """
    Draw an analog clock with hour and minute hands
    """
    # Create circle for clock face
    circle = patches.Circle((0.5, 0.5), 0.45, fill=False, edgecolor='black', linewidth=3)
    ax.add_patch(circle)

    # Draw the 60 ticks
    for i in range(60):
        angle = np.radians(6 * i - 90)  # 6 degrees per tick, -90 to start at top

        if i % 5 == 0:  # Major ticks (every 5 minutes)
            x_start = 0.5 + 0.42 * np.cos(angle)
            y_start = 0.5 + 0.42 * np.sin(angle)
            x_end = 0.5 + 0.48 * np.cos(angle)
            y_end = 0.5 + 0.48 * np.sin(angle)
            ax.plot([x_start, x_end], [y_start, y_end], 'k-', linewidth=2)
        else:  # Minor ticks
            x_start = 0.5 + 0.44 * np.cos(angle)
            y_start = 0.5 + 0.44 * np.sin(angle)
            x_end = 0.5 + 0.48 * np.cos(angle)
            y_end = 0.5 + 0.48 * np.sin(angle)
            ax.plot([x_start, x_end], [y_start, y_end], 'k-', linewidth=1)

    # Draw numbers 1-12
    for i in range(1, 13):
        angle = np.radians((360 - (i-3) * 30)%360)  # 30 degrees per hour
        x = 0.5 + 0.35 * np.cos(angle)
        y = 0.5 + 0.35 * np.sin(angle)
        ax.text(x, y, str(i), ha='center', va='center', fontsize=14, fontweight='bold')

    # Draw center dot
    center_dot = patches.Circle((0.5, 0.5), 0.03, fill=True, edgecolor='black', facecolor='black')
    ax.add_patch(center_dot)

    # Calculate hand angles
    # Hour hand: moves 30 degrees per hour + 0.5 degrees per minute
    hour_angle = np.radians(-30 * (hours % 12) - 0.5 * minutes + 90)
    # Minute hand: moves 6 degrees per minute
    minute_angle = np.radians(-6 * minutes + 90)

    # Draw hour hand (shorter, thicker)
    hour_hand_length = 0.25
    hour_x = [0.5, 0.5 + hour_hand_length * np.cos(hour_angle)]
    hour_y = [0.5, 0.5 + hour_hand_length * np.sin(hour_angle)]
    ax.plot(hour_x, hour_y, 'k-', linewidth=6)

    # Draw minute hand (longer, thinner)
    minute_hand_length = 0.35
    minute_x = [0.5, 0.5 + minute_hand_length * np.cos(minute_angle)]
    minute_y = [0.5, 0.5 + minute_hand_length * np.sin(minute_angle)]
    ax.plot(minute_x, minute_y, 'k-', linewidth=4)

    # Set axis properties
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.axis('off')

    if title:
        ax.set_title(title, fontsize=12, fontweight='bold', pad=10)

# Generate time data
times_data = []
answers = []

# Generate random times
for i in range(40):
    hours = random.randint(1, 12)
    minutes = random.randint(0, 59)

    # Create time string
    time_str = f"{hours}:{minutes:02d}"
    times_data.append((hours, minutes))
    answers.append(time_str)

# Add specific times for quarter, half, and o'clock
special_times = [
    (3, 0, "3:00 (three o'clock)"),
    (6, 15, "6:15 (quarter past six)"),
    (9, 30, "9:30 (half past nine)"),
    (12, 45, "12:45 (quarter to one)"),
    (2, 0, "2:00 (two o'clock)"),
    (5, 15, "5:15 (quarter past five)"),
    (10, 30, "10:30 (half past ten)"),
    (4, 45, "4:45 (quarter to five)"),
    (7, 0, "7:00 (seven o'clock)"),
    (8, 15, "8:15 (quarter past eight)"),
]

special_times_data = [(h, m, ans) for h, m, ans in special_times]
times_data.extend([(h, m) for h, m, _ in special_times])
answers.extend([ans for _, _, ans in special_times])

# Create PDF-like document with all clocks
print("📋 CLOCK READING ASSIGNMENT - 50 QUESTIONS")
print("=" * 60)
print("Student Name: ________________     Date: ________________")
print("=" * 60)
print()

# Create figure with 50 clocks (10 rows × 5 columns)
num_clocks = 50
cols = 5
rows = 10

fig, axes = plt.subplots(rows, cols, figsize=(20, 24))
fig.suptitle('Tell the Time - Clock Reading Assignment', fontsize=20, fontweight='bold', y=0.995)

flat_axes = axes.flatten()

for idx, (ax, (hours, minutes)) in enumerate(zip(flat_axes, times_data)):
    question_num = idx + 1
    draw_clock(ax, hours, minutes, title=f"Question {question_num}")

plt.tight_layout()
plt.savefig('clock_assignment.png', dpi=150, bbox_inches='tight')
print("✅ Clock assignment image saved as 'clock_assignment.png'")
plt.close()

# Create answer sheet
print("\n" + "=" * 60)
print("ANSWER KEY")
print("=" * 60)
print()

for idx, (answer) in enumerate(answers, 1):
    print(f"Question {idx:2d}: {answer}")

# Create individual clock images for reference
print("\n📁 Creating individual clock images...")
os.makedirs('individual_clocks', exist_ok=True)

for idx, (hours, minutes) in enumerate(times_data, 1):
    fig, ax = plt.subplots(1, 1, figsize=(6, 6))
    draw_clock(ax, hours, minutes, title=f"Question {idx}")
    plt.savefig(f'individual_clocks/clock_{idx:02d}.png', dpi=100, bbox_inches='tight')
    plt.close()

print(f"✅ Created 50 individual clock images in 'individual_clocks' folder")
