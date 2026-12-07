# 🔐 Secure Password Generator (Windows CLI)

Hi, I'm Tim. I'm 15 years old and I've been learning Python for 3 weeks. 
This is my first real-world project to automate my own password management.

This is a custom Windows CLI tool for generating cryptographically secure passwords. 
It uses the built-in `secrets` module instead of `random` for real security and automatically copies the generated password to your clipboard.

## ✨ Features
* **Cryptographically Secure:** Uses Python's `secrets` module.
* **Auto-Clipboard:** Automatically copies the password to your clipboard using `pyperclip`.
* **Colored Output:** Stylish terminal UI powered by `colorama`.
* **Windows Integration:** Includes a `.bat` file for quick launch via `Win + R`.

## 🚀 How to use
1. Install the required libraries:
   `pip install pyperclip colorama`
2. Run the `genpass.bat` file or launch the script via Python:
   `python generatepassword.py`
3. Enter the desired password length (e.g., 16).
4. The password will be generated, displayed in red, and copied to your clipboard instantly!
5. Type `close` or press `Enter` to safely exit the tool.