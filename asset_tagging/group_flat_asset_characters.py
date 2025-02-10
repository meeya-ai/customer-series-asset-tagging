import os
import shutil
import argparse


def group_assets_by_prefix(directory):
    """
    Groups files in the given directory based on their first two words separated by underscores.
    Moves files into folders named after their common prefix.

    Folder Structure Before:
    /directory
      file1_A_B_C.png
      file2_A_B_D.png
      file3_X_Y_Z.png

    Folder Structure After:
    /directory
      /A_B
        file1_A_B_C.png
        file2_A_B_D.png
      /X_Y
        file3_X_Y_Z.png

    """
    if not os.path.exists(directory):
        print(f"Directory '{directory}' does not exist.")
        return

    files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]

    grouped_files = {}
    for file in files:
        if file.startswith('.'):
            continue  # Skip hidden files like .DS_Store

        parts = file.split('_')
        if len(parts) < 2:
            continue  # Skip files that don't have at least two words

        folder_name = f"{parts[0]}_{parts[1]}"
        if folder_name not in grouped_files:
            grouped_files[folder_name] = []

        grouped_files[folder_name].append(file)

    for folder, file_list in grouped_files.items():
        folder_path = os.path.join(directory, folder)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

        for file in file_list:
            src = os.path.join(directory, file)
            if not os.path.isfile(src):
                continue  # Skip if not a valid file
            dst = os.path.join(folder_path, file)
            shutil.move(src, dst)

    print("Assets grouped successfully.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Group assets by prefix in a given directory.")
    parser.add_argument("directory", type=str, help="Path to the directory containing assets.")
    args = parser.parse_args()

    group_assets_by_prefix(args.directory)
