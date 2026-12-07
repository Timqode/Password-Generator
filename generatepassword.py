import secrets
import string
import pyperclip
from colorama import Fore, Style, init
init()
all_symbols = string.ascii_letters + string.digits + string.punctuation
while True:
    length = input(Fore.MAGENTA + "Enter: " + Style.RESET_ALL).strip().lower()
    if length == "close" or length == "":
        break
    else: password = ''.join(secrets.choice(all_symbols) for _ in range(int(length)))
    print(Fore.GREEN + "Result:" + Style.RESET_ALL, Fore.RED + password + Style.RESET_ALL) 
    pyperclip.copy(password)

