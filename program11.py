import os
from os import path

def print_directory_contents(dir_path='.'):
    try:
        entries = os.listdir(dir_path)
    except (FileNotFoundError, PermissionError, OSError) as e:
        print(f"Error accessing directory '{dir_path}': {e}")
        return

    print(f"Contents of directory: {dir_path}")
    for entry in entries:
        full_path = path.join(dir_path, entry)
        if path.isdir(full_path):
            print(f"[DIR]  {entry}")
        elif path.isfile(full_path):
            print(f"[FILE] {entry}")
        else:
            print(f"[OTHER] {entry}")

if __name__ == "__main__":
    # Replace '.' with the path of the directory you want to inspect
    print_directory_contents('.')
