import time
import json
import ctypes
from datetime import datetime

# Get active window title
def get_active_window():
    windows_core        = ctypes.windll.user32                                              # Loads Windows core
    current_window      = windows_core.GetForegroundWindow()                                # Get active window ID
    character_count     = windows_core.GetWindowTextLengthW(current_window)                 # Window ID character length
    empty_container     = ctypes.create_unicode_buffer(character_count + 1)                 # Create custom container to hold window title text
    windows_core.GetWindowTextW(current_window, empty_container, character_count + 1)       # Add window title text inside container
    return empty_container.value or "unknown"                                               # Output title or default unknown string


# Save log
def save_log(activity_log, file_name="window_logger.json"):
    with open(file_name, "w", encoding="utf-8") as open_file:       # Crate/Open file
        json.dump(activity_log, open_file, indent=2)                # Write data to file

# Main loop
def main():
    rec_swiched_data    = []        # Empty list, store swiched window
    previous_window     = None      # Empty placeholder for last window
    switch_count        = 0         # Starting count

    print("Welcome to Windows focus tracker.\nPress Ctrl+C to stop.\n")

    # Run method with exception handling
    try:
        while True:
            current_window_run = get_active_window()
            
            # If same window, skip & ignore empty titles --> Get current date & time
            if current_window_run != previous_window and current_window_run:
                current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")     
                
                # If memory container holds title text (Not empty) --> Count new active window
                if previous_window is not None:
                    switch_count += 1
                
                # Terminal output, timestamp & title
                print(f"[{current_time}] {current_window_run}")     
                
                # Add dictionary with timestamp, window title & switch count to our data list
                rec_swiched_data.append({
                    "time":             current_time,
                    "window":           current_window_run,
                    "switch_number":    switch_count
                })

                previous_window = current_window_run # Update memory container
            time.sleep(0.5)
    
    # Exception handling for exit --> Save log & print final message
    except KeyboardInterrupt:
        save_log(rec_swiched_data)
        print(f"\nDone! Amount of switches saved: {switch_count}.\nSaved as window_logger.json")

if __name__ == "__main__":
    main()
