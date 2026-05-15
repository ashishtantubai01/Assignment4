# Execute OS Commands

## Problem Statement

Write a Python program which executes a list of OS commands and displays the output in the required dictionary format.

The program should:

- Execute multiple OS commands
- Remove duplicate commands
- Continue execution even if one command fails
- Display output, error and status for each command

---

## Technologies Used

- Python 3
- subprocess module
- json module

---

## Project Structure

```bash
q1_execute-os-commands/
│
├── main.py
├── README.md
```

---

## Commands Used

```python
commands = ["cd", "dir", "date /T", "fakecommand", "dir"]
```

---

## How to Run the Project

### Step 1: Clone Repository

```bash
git clone <repository-link>
```

### Step 2: Move to Project Folder

```bash
cd q1_execute-os-commands
```

### Step 3: Run the Program

```bash
python main.py
```

---

## Sample Output

```json
[
    {
        "cd": {
            "output": "C:\\Users\\ashish.tantubai\\Desktop\\Assignment4\\q1_execute-os-commands",
            "error": "",
            "status": "success"
        }
    },
    {
        "date /T": {
            "output": "15-05-2026",
            "error": "",
            "status": "success"
        }
    },
    {
        "fakecommand": {
            "output": "",
            "error": "Command 'fakecommand' returned non-zero exit status 1.",
            "status": "failed"
        }
    }
]
```

---

## Features

- Executes OS commands
- Handles command execution errors
- Removes duplicate commands
- Displays output in JSON format
- Continues execution after failure

---

## Author

Ashish Tantubai