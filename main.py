import os

LINE = ("Swipe right if you can handle commitment: three mustards I'll never finish, "
        "a mystery container I've sworn never to identify, and greens that wilt "
        "faster than I reply.")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
