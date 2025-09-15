import os
from datetime import datetime, timedelta

def generate_time_sequence():
    """Generate time sequence from 9:15 to 15:30 with 5-minute intervals, skipping specified times"""
    
    # Times to skip
    skip_times = [
    '10:00',
    '11:40','11:50',
    '12:20','12:25','12:45',
    '13:20'
]



    
    # Convert skip times to HH-MM format
    skip_times = [t.replace(':', '-') for t in skip_times]
    
    # Generate all times from 9:15 to 15:30 with 5-minute intervals
    start_time = datetime.strptime('09:15', '%H:%M')
    end_time = datetime.strptime('15:30', '%H:%M')
    
    time_sequence = []
    current_time = start_time
    
    while current_time <= end_time:
        time_str = current_time.strftime('%H-%M')
        if time_str not in skip_times:
            time_sequence.append(time_str)
        current_time += timedelta(minutes=5)
    
    return time_sequence

def rename_files():
    """Rename all PNG files in the current directory"""
    
    # Get current directory
    current_dir = os.getcwd()
    
    # Get all PNG files
    png_files = [f for f in os.listdir(current_dir) if f.lower().endswith('.png')]
    png_files.sort()  # Sort to ensure consistent ordering
    
    print(f"Found {len(png_files)} PNG files")
    
    # Generate time sequence
    time_sequence = generate_time_sequence()
    print(f"Generated {len(time_sequence)} time slots")
    
    # Print the time sequence for verification
    print("\nTime sequence:")
    for i, time_str in enumerate(time_sequence, 1):
        print(f"{i:2d}. {time_str}")
    
    # Check if counts match
    if len(png_files) != len(time_sequence):
        print(f"\n⚠️  INCONSISTENCY DETECTED:")
        print(f"Number of PNG files: {len(png_files)}")
        print(f"Number of time slots: {len(time_sequence)}")
        print(f"Difference: {abs(len(png_files) - len(time_sequence))}")
        
        if len(png_files) > len(time_sequence):
            print("There are more files than time slots!")
        else:
            print("There are more time slots than files!")
        
        response = input("\nDo you want to continue with the renaming? (y/n): ")
        if response.lower() != 'y':
            print("Renaming cancelled.")
            return
    
    print(f"\n✅ File count matches time slot count: {len(png_files)}")
    
    # Perform renaming
    print("\nRenaming files...")
    renamed_count = 0
    
    for i, (old_file, time_str) in enumerate(zip(png_files, time_sequence)):
        new_name = f"15-09-2025 KPITTECH 1280 {time_str}.png"
        old_path = os.path.join(current_dir, old_file)
        new_path = os.path.join(current_dir, new_name)
        
        try:
            os.rename(old_path, new_path)
            print(f"{i+1:2d}. {old_file} → {new_name}")
            renamed_count += 1
        except Exception as e:
            print(f"❌ Error renaming {old_file}: {e}")
    
    print(f"\n✅ Successfully renamed {renamed_count} files")

if __name__ == "__main__":
    print("File Renaming Script")
    print("===================")
    rename_files()
