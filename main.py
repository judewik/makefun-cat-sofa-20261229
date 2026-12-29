import os
import shutil

def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile("entry.jpg", "/output/entry.png")

if __name__ == "__main__":
    main()
