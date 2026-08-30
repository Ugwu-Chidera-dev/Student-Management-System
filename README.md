# Student Management System

A modular command-line Student Management System built with Python. The application allows users to manage student records, search for students, display academic information, and perform basic academic performance analysis.

## Features

* Add new students
* Remove existing students
* Search students by:

  * Student ID
  * Student name
  * Department
* Display individual student records
* Display all student records
* Calculate a student's average score
* Identify the top-performing student
* Validate duplicate student IDs
* Validate duplicate courses
* Validate the number of courses entered
* Modular package-based project structure

## Technologies

* **Python**
* Python dictionaries for in-memory data storage
* Python modules and packages
* Functions
* Loops and conditional statements
* Input validation

## Project Structure

```text
Student-Management-System/
│
├── main.py
│
└── student_management/
    ├── __init__.py
    ├── student_functions.py
    ├── calculations.py
    └── database.py
```

### Package Structure

The core functionality of the application is organized into a Python package, allowing the modules to be imported and reused within the project.

* `student_functions.py` handles student record operations such as adding, removing, searching, and displaying students.
* `calculations.py` handles academic calculations such as student averages and identifying the top student.
* `database.py` contains the current in-memory student data.
* `__init__.py` makes the directory a Python package and provides a central location for package-level configuration or imports.
* `main.py` serves as the application's entry point and handles the command-line interface.

## How It Works

When the application starts, users are presented with a menu containing the available services:

```text
----- STUDENT MANAGEMENT SYSTEM -----

1. Add Student
2. Remove Student
3. Search Student
4. Calculate Average
5. Find Top Student
6. Display Students
7. Exit
```

The selected option determines which function from the package is executed.

For example, the main application imports functionality from the package rather than keeping all of the program logic inside `main.py`.

## Example

A user can add a student by providing:

```text
Student ID
Student Name
Student Age
Student Department
Student Level
Number of Courses
Course Names
Course Grades
```

The application then stores the student's information in the student data structure.

Users can subsequently search for the student, display their information, or calculate their average score.

## Data Storage

The current version uses a Python dictionary as **in-memory data storage**.

This means changes made during a program session are not permanently saved after the application closes.

Future versions may introduce persistent storage using technologies such as:

* JSON
* SQLite
* MySQL

## What I Learned

This project helped me practice and apply:

* Python functions
* Dictionaries and nested data structures
* Loops and conditional logic
* Modular programming
* Python packages and imports
* Input validation
* Searching and filtering data
* Basic data processing and calculations
* Structuring a multi-file Python application

## Future Improvements

Planned improvements include:

* Add persistent database storage
* Improve error handling for invalid user input
* Add stronger data validation
* Improve the separation between application logic and user interface
* Add automated tests
* Introduce a graphical or web interface
* Replace in-memory storage with SQLite

## Author

**Chidera Ugwu**

Computer Science Student | Babcock University

* LinkedIn: linkedin.com/in/chidera-ugwu-valentine
* GitHub: github.com/Ugwu-Chidera-dev
