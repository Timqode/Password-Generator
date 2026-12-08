# 🔐 Secure Password Generator (CLI)

Hi, I'm Tim. I'm 15 years old and I've been learning Python for 3 weeks. This is my first real-world project to automate my own password management.

This is a lightweight, cross-platform CLI tool for generating cryptographically secure passwords. It uses Python's built-in `secrets` module instead of `random` for real security and automatically copies the generated password to your clipboard.

## 📸 Preview
![App Preview](preview.png)

## ✨ Features
* **Cryptographically Secure:** Uses Python's `secrets` module.
* **Auto-Clipboard:** Automatically copies the password to your clipboard using `pyperclip`.
* **Colored Output:** Clean terminal UI powered by `colorama`.

## 🚀 How to use
1. Download the repository (**Code → Download ZIP**) and extract the files.
2. Install the required libraries:
   `pip install pyperclip colorama`
3. Run the script (double-click `generatepassword.py` on Windows or launch via terminal):
   `python generatepassword.py`
4. Enter the desired password length (e.g., 16). The password will appear on screen and copy to your clipboard instantly.
5. Type `close` or press `Enter` to exit.