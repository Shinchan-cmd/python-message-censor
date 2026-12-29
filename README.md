# 🛡️ Python Message Censor

A beginner-friendly message censoring application built using Python. This terminal-based application detects predefined inappropriate words and phrases in user messages and replaces them with asterisks (`*`).

## 🚀 Features

- Detect predefined inappropriate words and phrases.
- Censor 51 predefined words and phrases.
- Case-insensitive word detection.
- Replace detected words with asterisks (`*`).
- Detect multiple inappropriate words in a single message.
- Check longer phrases before shorter words.
- Preserve the original text that is not censored.
- Interactive terminal menu.
- Option to censor multiple messages or exit the application.

## 🛠️ Technologies Used

- Python 3
- `re` (Regular Expressions) module

## 📂 Project Structure

```text
python-message-censor/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
│
└── tests/
    └── test_main.py
```

## 📥 Installation

**1. Clone the repository**

```bash
git clone https://github.com/Shinchan-cmd/python-message-censor.git
```

**2. Navigate to the project folder**

```bash
cd python-message-censor
```

**3. Install the required dependencies**

```bash
pip install -r requirements.txt
```

No external packages are required. The project uses Python's built-in modules.

## ▶️ How to Run

Execute the following command:

```bash
python main.py
```

## 💻 Available Operations

1. Censor a message
2. Detect predefined inappropriate words and phrases
3. Replace detected words with asterisks
4. Exit the application

## 📸 Example Output

**Example 1: Message containing inappropriate words**

```text
Welcome to the Message Censor!

Enter 'censor' to censor a message or 'exit' to quit: censor

Enter a message to censor: This is damn annoying!

Censored message:
This is **** annoying!
```

**Example 2: Message without matching words**

```text
Enter 'censor' to censor a message or 'exit' to quit: censor

Enter a message to censor: Have a wonderful day.

Message is clean. No listed words or phrases were found.
```

**Example 3: Exiting the application**

```text
Enter 'censor' to censor a message or 'exit' to quit: exit

Exiting the program.
```

## 🧪 Run Tests

Execute the following command to run the automated tests:

```bash
python -m unittest discover -s tests -v
```

## 📚 Learning Objectives

This project helped me practice:

- Python variables and data types
- User input and output
- Lists and string manipulation
- Conditional statements (`if`, `else`)
- While and for loops
- Functions and return values
- String replacement
- Importing Python modules
- Regular expressions (`re`)
- Basic unit testing using `unittest`

## ⚠️ Disclaimer

This project is developed for educational purposes only.

It uses a predefined list of inappropriate words and phrases to perform basic text filtering. It does not understand context, meaning or intent, and it cannot detect every inappropriate expression. Some words may also be harmless depending on their context.

This is a simple educational text-censoring application, not a complete content moderation system.

## 👨‍💻 Author

**Shinchan-cmd**

GitHub: [https://github.com/Shinchan-cmd](https://github.com/Shinchan-cmd)

---

⭐ If you find this project useful, consider giving the repository a star!
