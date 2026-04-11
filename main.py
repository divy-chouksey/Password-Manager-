import hashlib
from maskpass import askpass
from prompt_toolkit import prompt
from prompt_toolkit.completion import WordCompleter

password_manager = {} 
def create_account():
    username = input("Enter your username: ")
    password = askpass("Enter your password: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    password_manager[username] = hashed_password
    print("Account Created !")

def login():
    username = input("Enter your username: ")
    password = askpass("Enter your password: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    if username in password_manager.keys() and password_manager[username] == hashed_password:
        print("Login Successfull")
    else:
        print("Invalid username or password")

def main():
    while True:
        # I have only used prompt_toolkit to make it interactice as a terminal application.
        # For a website it might not be useful 
        print("Options are : ","Create An Account","Login","Close",sep="\n")
        options = ["Create An Account","Login","Close"]
        completer = WordCompleter(options)
        result = prompt("Choose an Option : ",completer=completer)
        print(f"You Selected : {result}")
        if result == "Create An Account":
            create_account()
        elif result == "Login":
            login()
        elif result == "Close":
            break
        else:
            print("Enter a valid option")

if __name__ == "__main__":
    main()
