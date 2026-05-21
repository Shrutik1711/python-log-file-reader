import os
import shutil

source_folder = "Downloads"

image_folder = "Images"
pdf_folder = "PDFs"

files = os.listdir(source_folder)

for file in files:

    if file.endswith(".jpg"):
        shutil.move(source_folder + "/" + file, image_folder)

    elif file.endswith(".pdf"):
        shutil.move(source_folder + "/" + file, pdf_folder)

print("Files Organized Successfully")
