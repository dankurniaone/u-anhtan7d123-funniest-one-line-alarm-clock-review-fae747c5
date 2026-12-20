import os

LINE = "★★★★★ Its 6:12 birdsong is so convincing my cat stalks the nightstand; I get up now just to referee."


def write_to(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(".", "output"))

    seen = set()
    for directory in targets:
        resolved = os.path.abspath(directory)
        if resolved in seen:
            continue
        seen.add(resolved)
        try:
            write_to(directory)
        except Exception:
            pass


if __name__ == "__main__":
    main()
