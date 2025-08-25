# error_handling.py
# Asks for a filename and safely attempts to read it

def main():
    try:
        filename = input("Enter the filename to read (e.g., input.txt): ").strip()
        if not filename:
            raise ValueError("Filename cannot be empty.")

        with open(filename, "r", encoding="utf-8") as f:
            print("\n File Content:\n")
            print(f.read())

    except FileNotFoundError:
        print("❌ Error: The file does not exist. Check the name and try again.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except UnicodeDecodeError:
        print("❌ Error: Could not decode the file (is it a binary file?).")
    except ValueError as ve:
        print(f"❌ {ve}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
