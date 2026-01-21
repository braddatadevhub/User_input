choice = input("Do you want to quit?, yes/no").lower()

def confirm():
    if choice == "yes":
        print("It was nice having you, see you soon.")
    else: 
        print("Glad you chose to stay.")

s = confirm()
4
