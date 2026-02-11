import os
from collections import defaultdict

# Directory containing the frame files
data_dir = 'final_train/obj_Train_data'

# Range of frames
start_frame = 0
end_frame = 508

# Dictionary to count occurrences of each ID

id_counts = defaultdict(int) # type: ignore

color_int_dict = {
    0: 'blue',
    1: 'brown',
    2: 'orange',
    3: 'red',
    4: 'green',
    5: 'yellow',
}

# Iterate through each frame file
for frame_num in range(start_frame, end_frame + 1):
    filename = f'frame_{frame_num:06d}.txt'
    filepath = os.path.join(data_dir, filename)
    
    if os.path.exists(filepath):
        with open(filepath, 'r') as file:
            for line in file:
                line = line.strip()
                if line:
                    parts = line.split()
                    if parts:
                        try:
                            id_num = int(parts[0])
                            id_counts[id_num] += 1
                        except ValueError:
                            print(f"Warning: Invalid ID in {filename}: {parts[0]}")
    else:
        print(f"Warning: File not found: {filename}")

# Print the counts for each unique ID
print("ID counts:")
for id_num in sorted(id_counts.keys()):
    print(f"ID {color_int_dict.get(id_num, 'unknown')}: {id_counts[id_num]}")

# Also print total unique IDs
unique_count = len(id_counts)
print(f"\nTotal unique IDs: {unique_count}")