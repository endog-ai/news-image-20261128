# This script stages the contest photo for grading by copying it to the output folder.
# It finds entry.jpg in this same folder, then writes it out as entry.png under /output.
import os, shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
print("wrote /output/entry.png")
