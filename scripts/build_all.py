"""Rebuild every Riri product from the source artwork in one command:

    pip install -r requirements.txt
    python scripts/build_all.py
"""
import os, runpy

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    for name in ("build_stickers", "build_printables", "build_merch", "build_planner", "build_site"):
        runpy.run_path(os.path.join(HERE, name + ".py"), run_name="__main__")
    print("All products rebuilt ✅")
