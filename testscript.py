from moviepy.editor import VideoFileClip

def generate_vertical_reel(input_mp4, output_mp4, start_sec, end_sec):
    """
    Slices a segment of a 16:9 video and center-crops it to 9:16 for Reels/Shorts.
    """
    print(f"Loading video and extracting {start_sec}s to {end_sec}s...")
    
    # 1. Load video and isolate the clip
    clip = VideoFileClip(input_mp4).subclip(start_sec, end_sec)
    
    # 2. Get current dimensions
    w, h = clip.size
    
    # 3. Calculate the math for a 9:16 crop
    # We keep the full height (h) and shrink the width (w) to fit 9:16
    target_ratio = 9 / 16
    new_width = h * target_ratio
    
    # Calculate the exact center of the original 16:9 frame
    x_center = w / 2
    y_center = h / 2
    
    # 4. Apply the crop
    print("Applying 9:16 center crop...")
    vertical_clip = clip.crop(
        width=new_width, 
        height=h, 
        x_center=x_center, 
        y_center=y_center
    )
    
    # Optional: Resize to standard 1080x1920 if the source wasn't 1080p
    if h != 1920:
        vertical_clip = vertical_clip.resize(height=1920)
    
    # 5. Render the final output
    print(f"Rendering final Reel to {output_mp4}...")
    vertical_clip.write_videofile(
        output_mp4, 
        codec="libx264", 
        audio_codec="aac", 
        threads=4, # Use multiple cores to speed up rendering
        preset="fast"
    )
    
    # Free up memory
    vertical_clip.close()
    clip.close()
    print("Done.")

# --- EXECUTION ---
# Imagine your LLM agent decided the best part is between 1m15s and 1m45s
generate_vertical_reel(
    input_mp4="downloaded_video.mp4", 
    output_mp4="final_reel.mp4", 
    start_sec=75.0, 
    end_sec=105.0
)