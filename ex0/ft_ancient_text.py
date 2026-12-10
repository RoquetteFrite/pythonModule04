import sys


def main() -> None:
    if len(sys.argv) <= 1:
        print(f"Usage: {sys.argv[0]} <file> ...")
        return
    print("=== Cyber Archives Recovery ===")
    for file_name in sys.argv[1:]:
        try:
            print(f"Accessing file {file_name!r}")
            file = open(file_name)
        except OSError as oe:
            print(f"Error opening file {file_name!r}:", oe)
            continue
        try:
            file_str = file.read()
        except (OSError, UnicodeDecodeError) as read_e:
            print(f"Error reading file {file_name!r}:", read_e)
        else:
            print("---\n")
            print(file_str, end='')
            print("\n---")
        finally:
            file.close()
            print(f"File {file_name!r} closed")


if __name__ == "__main__":
    main()
