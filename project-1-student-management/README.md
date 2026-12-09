# Student Management System

A Python console application for creating, reading, searching, updating, and deleting student records. Records are saved in `students.json`, so they remain available after the program closes.

## Features

- Add student records with ID, name, course, and marks.
- View records in a readable table.
- Search by student ID or name.
- Update and delete records.
- Validate required fields, duplicate IDs, and marks from 0 to 100.
- Handle missing or invalid saved JSON data without crashing.

## Requirements

- Python 3.10 or newer
- No external packages

## Run

From this directory, run:

```bash
python main.py
```

Choose an option from the menu and follow the prompts. The application creates `students.json` after the first successful add, update, or delete operation.

## Project structure

```text
project-1-student-management/
├── main.py
└── README.md
```

## Future improvements

- Add sorting and pagination for large record sets.
- Add a graphical or web interface.
- Add automated tests and database storage.

