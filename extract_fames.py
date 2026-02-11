import cv2
import os

def extract_frames(video_path, output_folder, target_fps=6):
    # Create output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Capture the video
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print(f"Error: Could not open video {video_path}")
        return

    # Get original video FPS
    original_fps = cap.get(cv2.CAP_PROP_FPS)
    print(f"Original FPS of the video: {original_fps}")
    
    # Calculate the interval: e.g., if video is 30fps and we want 6fps, 
    # we need to save every 5th frame (30 / 6 = 5).
    frame_interval = int(original_fps / target_fps)
    
    frame_count = 0
    saved_count = 0

    print(f"Processing '{video_path}'...")
    print(f"Original FPS: {original_fps}. Extracting 1 frame every {frame_interval} frames.")

    while True:
        success, frame = cap.read()
        
        if not success or frame_count > 508:  # Stop after processing 508 frames or if video ends
            break  # Video is finished

        # Only save if the current frame count is a multiple of the interval
        if frame_count % frame_interval == 0:
            # Construct filename: e.g., "skittles_001.jpg"
            # Using the video filename as a prefix helps keep data organized
            video_name = os.path.splitext(os.path.basename(video_path))[0]
            filename = f"{output_folder}/{video_name}_{frame_count:04d}.jpg"
            
            cv2.imwrite(filename, frame)
            saved_count += 1

        frame_count += 1

    cap.release()
    print(f"Done! Saved {saved_count} images to '{output_folder}'.")

# --- USAGE ---
# Run this for your Skittles video
# extract_frames("./skittles_v_slow_006.MOV", "dataset/images_skittles", target_fps=6)

# Run this for your M&Ms video
extract_frames("./m_n_m_v_slow_003.MOV", "dataset/images_mms", target_fps=30)