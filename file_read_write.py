# file_read_write.py
# Reads 'input.txt', modifies content (makes it UPPERCASE), and writes to 'output.txt'

def transform(text: str) -> str:
    # Example transformation: make everything UPPERCASE
    return text.upper()

def main():
    try:
        with open("input.txt", "r", encoding="utf-8") as infile:
            content = infile.read()

        modified = transform(content)

        with open("output.txt", "w", encoding="utf-8") as outfile:
            outfile.write(modified)

        print(" Done! Modified content written to 'output.txt'.")
    except FileNotFoundError:
        print("❌ 'input.txt' was not found. Make sure it exists in this folder.")
    except PermissionError:
        print("❌ Permission error. Close the file if it’s open elsewhere and try again.")
    except Exception as e:
        print(f" Unexpected error: {e}")

if __name__ == "__main__":
    main()
