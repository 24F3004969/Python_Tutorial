from tabulate import tabulate

def check_for_user_and_pass(name, passw):
    return True


def show_help():
    print("""
  Available Commands:
  items   - View all available products
  buy     - Purchase an item
  cart    - View your current cart
  help    - Show this command menu
  exit    - Close the store
""")


def store():
    items = {"apple": 50, "milk": 30, "bread": 40}
    cart = []
    table_data = [[k.capitalize(), f"₹{v}"] for k, v in items.items()]
    show_help()
    while True:
        messsage=str(input('Command : '))
        if messsage.lower()=='exit':
            break
        elif messsage.lower()=='items':
            print(tabulate(table_data, headers=["Item", "Price"], tablefmt="grid"))




splash_screen = r"""
 _____           _ _                    _____ _                 
/  ___|         | (_)                  /  ___| |                
\ `--.  __ _  __| |_  __ _ _   _  ___  \ `--.| |_ ___  _ __ ___ 
 `--. \/ _` |/ _` | |/ _` | | | |/ _ \  `--. \ __/ _ \| '__/ _ \
/\__/ / (_| | (_| | | (_| | |_| |  __/ /\__/ / || (_) | | |  __/
\____/ \__,_|\__,_|_|\__, |\__,_|\___| \____/ \__\___/|_|  \___|
                        | |                                     
                        |_|                                     
"""

user_name = input("Enter the user name: ")
password = input("Enter the password: ")

if check_for_user_and_pass(user_name, password):
    print("\x1b[2J\x1b[3J\x1b[H")
    print(splash_screen)
    print("Welcome to the store!")
    store()
else:
    print("Invalid user name or password, please try again.")
