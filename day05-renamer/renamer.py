import os

def rename_files(folder, prefix):
    for i, filename in enumerate(os.listdir(folder), start=1):
        old_path = os.path.join(folder, filename)
        new_filename = f"{prefix}_{i}{os.path.splitext(filename)[1]}"
        new_path = os.path.join(folder, new_filename)
        os.rename(old_path, new_path)
        print(filename, "->", new_filename)

rename_files(r"F:\Pictures\phto", "Rizvii")