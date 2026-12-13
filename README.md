# Library Management System

A command-line library management system built with Python, using object-oriented programming.

## Features

- Add books and search them by title
- Register members
- Borrow and return books (each member can borrow up to 3 books)
- Data is saved to JSON files, so the library remembers everything between runs

## Project structure

```
library-management-system/
├── library/
│   ├── book.py       # Book class
│   ├── member.py     # Member class
│   └── library.py    # Library class (manages books and members)
├── main.py           # Text menu
└── README.md
```

## How to run

1. Install Python 3
2. Clone this repo:
   ```
   git clone https://github.com/Cynthia0344/library-management-system.git
   ```
3. Go into the folder and run:
   ```
   python main.py
   ```

## Example

```
1. Add book
2. List books
3. Register member
4. Borrow book
5. Return book
6. Search by title
7. Quit
Choose:
```

## What I learned
## Running the tests

```
pip install pytest
python -m pytest
```
- Designing classes that work together (Book, Member, Library)
- Using dictionaries and lists to store data
- Saving and loading data with JSON
- Using Git and GitHub to track my progress

## Author

Built by Cynthia as a practice project while studying Mathematics and Computer Science.