# import os
# import shutil
# folder = r"F:\e com"

# files = os.listdir(folder)
# print(files)
# # for file in files:
# #     name, ext = os.path.splitext(file)
# #     print(file, "->", ext)
# # for file in files:
# #     name, ext = os.path.splitext(file)
# #     ext = ext.lower()

# #     if ext in [".jpg", ".png", ".jpeg"]:
# #         print(file, "-> Images me jayegi")
# #     elif ext in [".pdf", ".txt", ".docx"]:
# #         print(file, "-> Documents me jayegi")
# #     elif ext in [".html", ".css", ".js"]:
# #         print(file, "-> Web me jayegi")
# #     elif ext == "":
# #         print(file, "-> Ye folder hai, chor do")
# #     else:
# #         print(file, "-> Others me jayegi")
# for file in files:
#     name, ext = os.path.splitext(file)
#     ext = ext.lower()

#     if ext in [".jpg", ".png", ".jpeg"]:
#         category = "Images"
#     elif ext in [".pdf", ".txt", ".docx"]:
#         category = "Documents"
#     elif ext in [".html", ".css", ".js"]:
#         category = "Web"
#     elif ext == "":
#         continue
#     else:
#         category = "Others"

#     new_folder = os.path.join(folder, category)
#     os.makedirs(new_folder, exist_ok=True)

#     old_path = os.path.join(folder, file)
#     new_path = os.path.join(new_folder, file)

#     shutil.move(old_path, new_path)
#     print(file, "->", category)
import os
import shutil

def organize(folder):
    files = os.listdir(folder)
    print(files)

    for file in files:
        name, ext = os.path.splitext(file)
        ext = ext.lower()

        if ext in [".jpg", ".png", ".jpeg"]:
            category = "Images"
        elif ext in [".pdf", ".txt", ".docx"]:
            category = "Documents"
        elif ext in [".html", ".css", ".js"]:
            category = "Web"
        elif ext == "":
            continue
        else:
            category = "Others"

        new_folder = os.path.join(folder, category)
        os.makedirs(new_folder, exist_ok=True)

        old_path = os.path.join(folder, file)
        new_path = os.path.join(new_folder, file)

        shutil.move(old_path, new_path)
        print(file, "->", category, "me chali gayi")

path = input("Enter your folder path: ")
organize(path)