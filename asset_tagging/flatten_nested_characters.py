import os
import shutil
import argparse


def flatten_directory_structure(directory):
    """
    Flattens a directory structure while keeping the main grouping intact.
    The final filenames will retain the parent folder and subfolder names,
    but assets belonging to the same group will remain grouped.

    Example:
    Before:
    /directory
        /ParentFolder
            /SubFolder
                asset1.png
                asset2.png

    After:
    /directory
        parentfolder_subfolder/asset1.png
        parentfolder_subfolder/asset2.png
    """
    if not os.path.exists(directory):
        print(f"Directory '{directory}' does not exist.")
        return

    for root, dirs, files in os.walk(directory, topdown=False):
        for file in files:
            file_path = os.path.join(root, file)
            relative_path = os.path.relpath(file_path, directory)
            parts = relative_path.split(os.sep)

            if len(parts) < 2:
                continue  # Skip files already in the root directory

            parent_folder = parts[0].replace(" ", "_").lower()
            subfolder = parts[-2].replace(" ", "_").lower()

            group_folder = os.path.join(directory, f"{parent_folder}_{subfolder}")
            if not os.path.exists(group_folder):
                os.makedirs(group_folder)

            new_file_path = os.path.join(group_folder, file.replace(" ", "_").lower())

            if not os.path.exists(new_file_path):
                shutil.move(file_path, new_file_path)
            else:
                print(f"Skipping duplicate file: {new_file_path}")

    for root, dirs, files in os.walk(directory, topdown=False):
        for dir_name in dirs:
            dir_path = os.path.join(root, dir_name)
            if not os.listdir(dir_path):
                os.rmdir(dir_path)

    print("Directory structure flattened while keeping grouping.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Flatten directory structure while keeping assets grouped.")
    parser.add_argument("directory", type=str, help="Path to the directory to be flattened.")
    args = parser.parse_args()

    flatten_directory_structure(args.directory)
