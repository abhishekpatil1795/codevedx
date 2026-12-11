# Password Generator & Strength Checker

A Python console application that generates customizable passwords and provides a transparent heuristic strength estimate.

## Features

- Generate passwords with uppercase letters, lowercase letters, numbers, and symbols.
- Require at least one character from each selected group.
- Use Python's `secrets` module for security-oriented random selection.
- Rate passwords as Weak, Medium, or Strong.
- Explain improvements such as increasing length or adding character groups.
- Handle invalid lengths and impossible character-group selections.

The strength rating is a basic local heuristic. It does not check leaked-password databases and cannot guarantee that a password is safe.

## Requirements and run

- Python 3.10 or newer
- No external packages

```bash
python main.py
```

## Project structure

```text
project-2-password-tool/
├── main.py
└── README.md
```

## Future improvements

- Add a non-persistent clipboard workflow.
- Add an optional offline list of common passwords.
- Add automated tests and a graphical interface.

