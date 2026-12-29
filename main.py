import os
import shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")
    os.chmod("/output/entry.png", 0o644)

if __name__ == "__main__":
    main()
