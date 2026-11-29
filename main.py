import os, shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
print("wrote /output/entry.png")
