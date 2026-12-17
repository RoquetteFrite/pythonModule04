def secure_archive(file_name: str, mode: str = "r",
                   content: str = "") -> tuple[bool, str]:
    if mode != "r" and mode != "w":
        return False, "Wrong opening mode"
    try:
        with open(file_name, mode) as f:
            if mode == "r":
                result = f.read()
                return True, result
            else:
                f.write(content)
                result = "Content successfully written to file"
                return True, result
    except (OSError, UnicodeDecodeError) as oe:
        result = str(oe)
        return False, result


def main() -> None:
    print("=== Cyber Archives Security ===")
    print()
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))
    print()
    print("Using 'secure_archive' to read from a regular file:")
    result = secure_archive(__file__)
    print(result)
    print()
    opened, message = result
    if not opened:
        return
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("new_content_file", "w", message))


if __name__ == "__main__":
    main()
