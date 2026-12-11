# Basic Rule-Based Chatbot (`CodeAlpha_BasicChatbot`)

A simple, beginner-friendly console chatbot written in pure Python for **Task 4** of the **CodeAlpha Python Programming Internship**.

## Objective

Build a simple text-based rule-based chatbot in Python that reads user messages from the console, matches common greetings, questions, thank-you phrases, and farewell commands using predefined rules, and keeps the conversation running until the user chooses to exit.

## Features

- Responds to greetings (`hello`, `hi`, `hey`)
- Replies to basic conversational questions (`how are you`, `what is your name`, `what can you do`)
- Responds politely to thank-you messages (`thank you`, `thanks`, `thanks a lot`)
- Handles uppercase, lowercase, and mixed-case input using `.lower()`
- Handles extra spaces and basic ending punctuation (`.`, `?`, `!`)
- Prompts the user gently when empty input is entered
- Displays a helpful default response for unknown messages
- Prints a clear farewell message before exiting when the user types `bye`, `goodbye`, or `exit`
- Uses only built-in Python with zero external libraries or APIs

## Python Concepts Used

| Concept | Purpose in This Project |
| :--- | :--- |
| **`input()` and `print()`** | Reads user messages from the console and displays the chatbot's replies cleanly. |
| **Functions (`def`)** | Separates the response rules (`get_bot_response`) from the conversation loop (`run_chatbot`). |
| **`if-elif-else` Statements** | Checks the cleaned user message against predefined rules and selects the right response or default fallback. |
| **`while True` Loop (`continue`, `break`)** | Keeps the chat running turn by turn, skips empty input with `continue`, and exits cleanly with `break` on `bye` or `exit`. |
| **String Methods (`.lower()`, `.strip()`, `.rstrip()`)** | Normalizes casing, removes extra whitespace, and trims ending punctuation so user input matches reliably. |

## Requirements

- Python 3.x installed on your system
- A terminal / command prompt or a code editor such as Visual Studio Code
- No third-party packages required

## Project Folder Structure

```text
CodeAlpha_BasicChatbot/
├── chatbot.py
└── README.md
```

## How to Run

### Option 1: Run in Visual Studio Code (VS Code)

1. Open **VS Code** and select **File > Open Folder...**, then open the `CodeAlpha_BasicChatbot` folder.
2. Click on `chatbot.py` in the Explorer sidebar to inspect the code.
3. Open the integrated terminal using `` Ctrl + ` `` (or **Terminal > New Terminal**).
4. Run the script:
   - On **Windows**: `python chatbot.py`
   - On **macOS / Linux**: `python3 chatbot.py`
   *(Alternatively, click the **Run Python File** play button in the top-right corner of VS Code.)*

### Option 2: Run from the Terminal / Command Prompt

1. Open your terminal and navigate into the `CodeAlpha_BasicChatbot` directory:
   ```bash
   cd path/to/CodeAlpha_BasicChatbot
   ```
2. Start the chatbot:
   ```bash
   python chatbot.py
   ```
   *(Use `python3 chatbot.py` on macOS or Linux if `python` is not mapped to Python 3.)*

## Sample Conversations

### Sample Conversation 1: Greetings and Basic Questions

```text
========================================
   Welcome to CodeBot (Basic Chatbot)   
========================================
Type 'bye' or 'exit' anytime to quit.

You: hello
Bot: Hi! How can I help you today?

You: how are you
Bot: I'm fine, thanks! How are you?

You: what is your name
Bot: I am CodeBot, a simple rule-based chatbot built with Python.

You: what can you do
Bot: I can reply to greetings, answer basic questions about myself, respond to thanks, and say goodbye when you type 'bye' or 'exit'.

You: bye
Bot: Goodbye! Have a wonderful day.
```

### Sample Conversation 2: Mixed Case, Thanks, Unknown Input, and `exit`

```text
========================================
   Welcome to CodeBot (Basic Chatbot)   
========================================
Type 'bye' or 'exit' anytime to quit.

You: HEY!
Bot: Hi! How can I help you today?

You: HOW ARE YOU?
Bot: I'm fine, thanks! How are you?

You: Thanks a lot!
Bot: You're welcome! Happy to help.

You: What is the weather today?
Bot: I'm sorry, I didn't understand that. Try saying 'hello', asking 'how are you', or typing 'bye' to exit.

You: EXIT
Bot: Goodbye! Have a wonderful day.
```

### Sample Conversation 3: Empty Input Handling and `goodbye`

```text
========================================
   Welcome to CodeBot (Basic Chatbot)   
========================================
Type 'bye' or 'exit' anytime to quit.

You: 
Bot: Please type a message so we can chat!

You: Hi
Bot: Hi! How can I help you today?

You: goodbye
Bot: Goodbye! Have a wonderful day.
```

## Test Cases

| Test ID | Input | Expected Output |
| :--- | :--- | :--- |
| **TC-01** | `hello` / `hi` / `hey` | `"Hi! How can I help you today?"` |
| **TC-02** | `how are you` | `"I'm fine, thanks! How are you?"` |
| **TC-03** | `what is your name` | `"I am CodeBot, a simple rule-based chatbot built with Python."` |
| **TC-04** | `what can you do` | `"I can reply to greetings, answer basic questions about myself, respond to thanks, and say goodbye when you type 'bye' or 'exit'."` |
| **TC-05** | `Thank you!` | `"You're welcome! Happy to help."` |
| **TC-06** | `HELLO!` (uppercase/mixed case) | `"Hi! How can I help you today?"` |
| **TC-07** | `tell me a joke` (unknown message) | `"I'm sorry, I didn't understand that. Try saying 'hello', asking 'how are you', or typing 'bye' to exit."` |
| **TC-08** | `""` (empty input) | `"Please type a message so we can chat!"` and continues the loop |
| **TC-09** | `bye` / `exit` | Prints `"Goodbye! Have a wonderful day."` and exits the program |

## Internship Reference

- **Internship Program:** CodeAlpha Python Programming Internship
- **Task:** Task 4 — Basic Chatbot
