import cowsay 
def main():
    

    while True:
        action = input("Do you want to search(s) or add(a) a name or quit(q)? ").strip().lower()
    
        if action == "s":
            target = input("Name to search: ").strip().lower()
            file_name = input("Enter the file name: ").strip()
            find_name(target,file_name)

        elif action == "a":
            new_name = input("Name to add: ").strip().lower()
            file_name = input("Enter the file name: ").strip()
            add_name(new_name,file_name)

        elif action == "q":
            print(cowsay.cow("Goodbye"))
            break

        else:
            print("Invaild choice. Please enter 's' , 'a' or 'q' ")
    
    
def find_name(target,file_name):
    found = False
    try:
        with open(file_name) as file:
            for num_line, line in enumerate(file,start = 1):
                if line.strip().lower() == target:
                    print(f"{target} is here on line {num_line} .")
                    found = True

        if not found:    
            print(f"{target} is not here")   
    except FileNotFoundError:
        print(f"Sorry, '{file_name}' was not found.")

def add_name(new_name,file_name):
    with open(file_name,"a") as file:
        file.write(f"{new_name}\n")
        print(f"{new_name} is added to {file_name}")

if __name__ == "__main__":
    main()

