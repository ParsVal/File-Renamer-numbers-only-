import os
from pathlib import Path

def rename_files_in_folder(folder_path, starting_number):
    """
    Automatically rename all files in a folder numerically starting from a given number.
    
    Args:
        folder_path: Path to the folder containing files to rename
        starting_number: The number to start renaming from (e.g., 3 will rename to 3, 4, 5, ...)
    
    Example:
        If folder has: image.jpg, photo.png, document.txt
        Starting number: 5
        Result: 5.jpg, 6.png, 7.txt
    """
    
    folder = Path(folder_path)
    
    if not folder.exists():
        print(f"Error: Folder '{folder_path}' does not exist.")
        return
    
    if not folder.is_dir():
        print(f"Error: '{folder_path}' is not a folder.")
        return
    
    # Get all files in the folder (excluding subdirectories)
    files = [f for f in folder.iterdir() if f.is_file()]
    
    if not files:
        print(f"No files found in '{folder_path}'.")
        return
    
    # Sort files by name to ensure consistent ordering
    files.sort()
    
    print(f"\nFound {len(files)} files in '{folder_path}':")
    for i, file in enumerate(files, 1):
        print(f"  {i}. {file.name}")
    
    print(f"\nWill rename starting from number: {starting_number}")
    
    # Create temporary names first to avoid conflicts
    temp_mapping = []
    
    for i, file in enumerate(files):
        new_number = starting_number + i
        extension = file.suffix  # Gets .jpg, .txt, etc.
        temp_name = f"TEMP_{new_number}_{i}{extension}"
        temp_path = folder / temp_name
        
        temp_mapping.append((file, temp_path, new_number, extension))
    
    # First pass: rename to temporary names
    for original, temp, _, _ in temp_mapping:
        original.rename(temp)
    
    # Second pass: rename to final names
    print("\nRenaming files:")
    for original, temp, new_number, extension in temp_mapping:
        final_name = f"{new_number}{extension}"
        final_path = folder / final_name
        temp.rename(final_path)
        print(f"  ✓ {original.name} → {final_name}")
    
    print(f"\nSuccessfully renamed {len(files)} files!")


def main():
    """Interactive mode for renaming files."""
    print("=" * 50)
    print("       AUTO FILE RENAMER BY STARTING NUMBER")
    print("=" * 50)
    print()
    
    # Get folder name from user
    folder_name = input("Enter folder name/path: ").strip()
    
    if not folder_name:
        print("Error: Folder name cannot be empty.")
        return
    
    # Get starting number from user
    try:
        starting_number = int(input("Enter starting number: ").strip())
    except ValueError:
        print("Error: Please enter a valid number.")
        return
    
    # Confirm before proceeding
    print(f"\n{'─' * 50}")
    print(f"Folder: {folder_name}")
    print(f"Starting number: {starting_number}")
    print(f"{'─' * 50}")
    
    confirm = input("\nProceed with renaming? (yes/no): ").strip().lower()
    
    if confirm in ['yes', 'y']:
        rename_files_in_folder(folder_name, starting_number)
    else:
        print("Operation cancelled.")


if __name__ == "__main__":
    main()