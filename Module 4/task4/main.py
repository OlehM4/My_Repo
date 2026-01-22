def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contact):
    name, phone = args
    try:
        contact[name] = int(phone)
    except Exception as e:
        print(f"The phone number must only contain numbers: {e}")
        return "Contact not added."
    return "Contact added."
    
def change_contact(args, contact):
    name, phone = args
    
    try:
        if name in contact:
            contact[name] = int(phone)
            return "Contact updated."
        return "Contact not defined!"
    except Exception as e:
        print(f"The phone number must only contain numbers: {e}")
        return "Contact not updated."
    
    
def show_phone(args, contact):
    name = args[0]
    
    if name in contact:
        return contact[name]
    
    return "Contact not defined!"
 
def show_all(contact):
    result = ""
    if contact == {}:
        return "No contacts."
    
    for name, phone in contact.items():
        result += f"{name} {phone}\n"
    return result

def main():
    contact = {}
    print("Welcome to the assistant bot")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)
        
        if command in ["exit", "close"]:
            print("Good bye!")
            break
        try:    
            if command == "hello":
                print("How can i help you?")    
            elif command == "add":
                print(add_contact(args, contact))
            elif command == "change":
                print(change_contact(args, contact))    
            elif command == "phone":
                print(show_phone(args, contact))
            elif command == "all":
                print(show_all(contact))
            else:
                print("Invalid code")
        except Exception as e:
            print(e)

if __name__ == "__main__":
    main()