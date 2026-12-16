import os

EXCUSE = (
    "My blanket had my legs hostage, my pillow was an accomplice, "
    "and they settled for nine more minutes."
)


def write_entry():
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(EXCUSE + "\n")


if __name__ == "__main__":
    write_entry()
