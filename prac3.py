def main():
    action = input("Do you want to (s)earch or (a)dd a name? ").strip().lower()
    
    if action == "s":
        target = input("Name to search: ").strip().lower()
        find_name(target)
    elif action == "a":
        new_name = input("Name to add: ").strip().lower()
        add_name(new_name)


def find_name(target, file_name="names.txt"):
    target = target.strip().lower()
    try:
        with open(file_name) as file:
            for num_line, line in enumerate(file, start=1):
                if line.strip().lower() == target:
                    print(f"{target} is here on line {num_line} .")
                    break
            else:
                print(f"{target} is not here")
    except FileNotFoundError:
        print(f"Sorry, '{file_name}' was not found.")


def add_name(new_name, file_name="names.txt", limit=100):
    new_name = new_name.strip().lower()
    try:
        with open(file_name, "r") as file:
            # Count only non-empty lines
            names = [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        names = []

    if len(names) >= limit:
        print(f"Cannot add '{new_name}'. '{file_name}' is full ({limit} names max).")
        return

    with open(file_name, "a") as file:
        file.write(f"{new_name}\n")
    print(f"Added '{new_name}' to '{file_name}' ({len(names) + 1}/{limit}).")


if __name__ == "__main__":
    main()
