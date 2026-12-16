
# BookBot

BookBot is a simple command-line application built with Python that
analyzes text files and generates word and character frequency reports.

## Features

- Count the total number of words in a text file.
- Calculate character frequencies.
- Perform case-insensitive character analysis.
- Sort character frequencies in descending order.
- Generate a formatted report in the terminal.

## Technologies

- Python
- Git
- GitHub

No external dependencies are required.

## Getting Started

### Requirements

- Python 3.9 or higher

### Clone the repository

```bash
git clone https://github.com/nicod212/bookbot.git
cd bookbot
```

### Usage

Run the program by providing the path to a text file:

```bash
python main.py books/frankenstein.txt
```

### Example Output

```text
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------
Found 75767 total words
--------- Character Count -------
e: 44538
t: 29493
a: 25894
o: 24494
...
============= END ===============
```

## Project Structure

```text
bookbot/
├── books/
│   ├── frankenstein.txt
│   ├── mobydick.txt
│   └── prideandprejudice.txt
├── main.py
├── stats.py
├── .gitignore
└── README.md
```

## What I Learned

- File handling in Python.
- Command-line arguments.
- Dictionaries, lists and tuples.
- String manipulation and data sorting.
- Modular programming.
- Version control with Git and GitHub.

## Acknowledgments

This project was developed as part of the
[Boot.dev](https://www.boot.dev) learning path.

Sample books are provided by
[Project Gutenberg](https://www.gutenberg.org/).
