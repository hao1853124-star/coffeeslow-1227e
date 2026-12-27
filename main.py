"""Monday-morning excuse, spoken by the coffee machine itself."""

monday_machine_excuse = (
    "I'm moving at exactly the speed you refilled my water "
    "on Friday: eventually, and with resentment."
)
excuse_character_cap = 160


def brew_the_excuse_line():
    import os

    excuse = monday_machine_excuse.strip()
    words = excuse.split()
    if len(words) < 5:
        raise ValueError("excuse is too thin to be a machine complaint")
    if len(excuse) > excuse_character_cap:
        raise ValueError("excuse overflows the character cap")
    if "Friday" not in excuse or "\n" in excuse:
        raise ValueError("excuse needs its Friday grievance on one line")
    out_dir = "/output" if os.path.isdir("/output") else "."
    destination = os.path.join(out_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as cup:
        cup.write(excuse + "\n")
    with open(destination, encoding="utf-8") as cup:
        if cup.read().strip() != excuse:
            raise RuntimeError("poured excuse does not match the recipe")
    return destination


if __name__ == "__main__":
    print(brew_the_excuse_line(), len(monday_machine_excuse))
