#!/usr/bin/env python3

import argparse
import os
import re


def normalize_dir_name(name):
    """
    Normalizes a directory name by:
      1. Removing anything in parentheses (including parentheses).
      2. Removing periods.
      3. Replacing sequences of double underscores with a single underscore.
      4. Removing hyphens.
      5. Removing ampersands.
      6. Trimming leading or trailing underscores.
      7. Repeating until no more changes occur.
    """

    old_name = name
    while True:
        new_name = old_name

        # 1. Remove anything inside parentheses (including parentheses)
        new_name = re.sub(r"\([^()]*\)", "", new_name)

        # 2. Remove '.' from names
        new_name = new_name.replace('.', '')

        # 3. Replace sequences of double underscores with single underscore
        new_name = re.sub(r'__+', '_', new_name)

        # 4. Remove hyphens
        new_name = new_name.replace('-', '')

        # 5. Remove ampersands
        new_name = new_name.replace('&', '')

        # 6. Remove leading/trailing underscores
        new_name = new_name.strip('_')

        # Repeat until stable
        if new_name == old_name:
            break
        old_name = new_name

    # In case the result is empty, you might want to decide on a fallback:
    if not new_name:
        new_name = "unnamed"

    return new_name


def rename_directories(start_path):
    """
    Recursively rename subdirectories in 'start_path' using the normalize_dir_name rules.
    """
    # Walk from the bottom up so we don’t rename a parent directory before its children.
    for root, dirs, files in os.walk(start_path, topdown=False):
        for d in dirs:
            old_dir_path = os.path.join(root, d)
            new_dir_name = normalize_dir_name(d)
            if new_dir_name != d:
                new_dir_path = os.path.join(root, new_dir_name)

                # Check for collisions
                if not os.path.exists(new_dir_path):
                    print(f"Renaming:\n  {old_dir_path}\n-> {new_dir_path}\n")
                    os.rename(old_dir_path, new_dir_path)
                else:
                    print(f"WARNING: Cannot rename '{old_dir_path}' to '{new_dir_path}' (already exists).")


def main():
    parser = argparse.ArgumentParser(
        description="Recursively rename directories, normalizing their names by removing parentheses and special characters."
    )
    parser.add_argument(
        "start_path",
        nargs='?',
        default=".",
        help="The starting directory to normalize (default is current directory)."
    )
    args = parser.parse_args()

    rename_directories(args.start_path)

    print("Directory normalization complete.")


if __name__ == "__main__":
    main()
