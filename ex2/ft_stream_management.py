import sys


def main() -> None:
    if len(sys.argv) <= 1:
        print(f"Usage: {sys.argv[0]} <file> ...")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    for file_name in sys.argv[1:]:
        # === Opening and printing file ===
        try:
            print(f"Accessing file {file_name!r}")
            file = open(file_name)
        except OSError as oe:
            print(f"[STDERR] Error opening file {file_name!r}:", oe,
                  file=sys.stderr)
            continue
        try:
            file_str = file.read()
        except (OSError, UnicodeDecodeError) as read_e:
            print(f"[STDERR] Error reading file {file_name!r}:", read_e,
                  file=sys.stderr)
            continue
        else:
            print("---\n")
            print(file_str, end='')
            print("\n---")
        finally:
            file.close()
            print(f"File {file_name!r} closed")
        # === ===
        print()
        # === Printing transformed# data ===
        print("Transform data:")
        print("---\n")
        file_hashtag = add_file_hashtag(file_str)
        print(file_hashtag, end='')
        print("\n---")
        # === ===
        # === Getting input ===
        try:
            new_file_name = my_input("New file name (or empty): ")
        except KeyboardInterrupt:
            print("\n[STDERR] Ctrl-C pressed. Quitting...", file=sys.stderr)
            return
        except EOFError:
            print("\n[STDERR] EOF signal received", file=sys.stderr)
            return
        # === ===
        # === If empty, skip ===
        if new_file_name == "":
            print("Not saving data")
            continue
        # === ===
        # === Opening and writing in file ===
        print(f"Saving data to {new_file_name!r}.")
        sys.stdout.flush()
        try:
            new_file = open(new_file_name, "w")
        except OSError as oe:
            print(f"[STDERR] Error opening file {new_file_name!r}:", oe,
                  file=sys.stderr)
            print("Data not saved")
            continue
        try:
            new_file.write(file_hashtag)
        except (ValueError, OSError) as write_e:
            print(f"[STDERR] Error writing file {new_file_name!r}", write_e,
                  file=sys.stderr)
        else:
            print(f"Data saved in {new_file_name!r}.")
        finally:
            new_file.close()
        # === ===


def my_input(prompt: str) -> str:
    print(prompt, end='')
    sys.stdout.flush()
    line = sys.stdin.readline()
    if line == "":
        raise EOFError
    return line.removesuffix("\n")


def add_file_hashtag(file_str: str) -> str:
    if file_str.endswith("\n"):
        newline = "\n"
    else:
        newline = ""
    return "\n".join([x + "#" for x in file_str.splitlines()]) + newline


if __name__ == "__main__":
    main()
