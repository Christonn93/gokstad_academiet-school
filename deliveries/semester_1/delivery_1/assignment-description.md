# Delivery_1 - Semester 1
**Generated:** 2025-11-11 14:33:29

**Source PDF:** `delivery_1.pdf`

## Gemini Summary

This document outlines "Arbeidskrav 1" (Work Requirement 1), a Python programming assignment for students in Backend-Programming and Cybersecurity at Gokstad Akademiet.

### General Information
- **Courses:** Backend-Programming (Topic 1), Cybersecurity (Topic 1)
- **Subject:** Introduction to Basic Programming with Python
- **Timeframe:** August 29, 2025 – October 03, 2025
- **Submission:** Python files must be delivered in a single `.zip` file.
- **Attachments:** `bokutlån.csv`

---

## 1. Basic Programming
This section focuses on fundamental programming concepts.

- **Oppgave 1.1:** Create a program that calculates the sum of all integers from 1 up to a user-provided positive integer using a `for` loop.
- **Oppgave 1.2:** Write a program that takes two sentences from the user, compares their lengths, and prints the longer sentence along with its character count.
- **Oppgave 1.3:** Generate the multiplication table (from 1 to 10) for a number input by the user.
- **Oppgave 1.4:** Swap two elements in a predefined list (`fruits`) based on two indices provided by the user. The program must handle invalid indices.
- **Oppgave 1.5:** Extend Oppgave 1.3 to allow the user to specify a custom interval `[m, n]` for the multiplication table and format the output neatly.

**Key Takeaways:**
- Understand and use loops (`for`).
- Handle user input and perform basic string/list manipulations.
- Implement conditional logic for validation.

---

## 2. Data Structures
This section deals with handling and manipulating different data structures.

- **Oppgave 2.1:** Write a program that reads a date string in "dd/mm/yyyy" format and validates it.
- **Oppgave 2.2:** Split a list containing interleaved names and ages into two separate lists: one for names and one for ages.
- **Oppgave 2.3:** Convert the two lists from Oppgave 2.2 into a dictionary where names are keys and ages are values. Print the content in a user-friendly format.
- **Oppgave 2.4:** Sort the dictionary from Oppgave 2.3 by age in descending order (oldest first).
- **Oppgave 2.5:** Create a new list from the sorted dictionary, maintaining the original interleaved format `["Name", Age, ...]`, but sorted by name.
- **Oppgave 2.6:** Convert the dataset from Oppgave 2.2 into a list of dictionaries, where each dictionary has the format `{"navn": "Name", "alder": Age}`.

**Key Takeaways:**
- Work with lists and dictionaries.
- Perform data validation and transformation between data structures.
- Sort data based on different criteria.

---

## 3. Functions
This section requires creating reusable functions for specific tasks.

- **Oppgave 3.1:** Create a function that validates if a given string is a valid IPv4 address. It should return `True` or `False`.
- **Oppgave 3.2:** Write a function that takes two date strings ("dd/mm/yyyy") and returns the number of days between them as a positive integer.
- **Oppgave 3.3:** Implement a function `rgb_to_hex` that converts RGB color values (e.g., `red=205, green=92, blue=92`) into a Hex color string (e.g., `"#CD5C5C"`). It must include error handling for invalid parameter values.
- **Oppgave 3.4:** Create a higher-order function that takes another function, its arguments, and an expected result as parameters. It should return `True` if the function's actual output matches the expected result, and `False` otherwise.

**Key Takeaways:**
- Define and use functions with parameters and return values.
- Implement specific logic for validation (IP addresses) and conversion (RGB to Hex).
- Understand the concept of higher-order functions.

---

## 4. File Structure and Sorting
This section involves programmatic file and directory manipulation.

- **Oppgave 4.1:** Write a function that creates a directory named `Files` and generates 30 empty files within it. Each file should have a random name (5-10 characters) and a random extension from `.txt`, `.csv`, or `.log`.
- **Oppgave 4.2:** Create a function that reads the files in the `Files` directory, creates a new directory `SortedFiles`, and moves the files into subdirectories (`txt-files`, `csv-files`, `log-files`) based on their file type.

**Key Takeaways:**
- Interact with the file system to create directories and files.
- Organize files programmatically based on their properties.

---

## 5. File Analysis
This section focuses on reading and analyzing data from the provided `bokutlån.csv` file. The program must handle missing data and invalid values.

**CSV Columns:**
- `Fornavn`, `Etternavn`, `Boktittel`, `Sjanger`, `Lånedato`, `Låneperiode`, `Forlenget`, `Tilbakelevert`

**Tasks:**
- **Oppgave 5.1:** Calculate and print the total number of days all loans were extended.
- **Oppgave 5.2:** Create a function to count and print the number of books borrowed per genre.
- **Oppgave 5.3:** Calculate and print the average loan period for all books, including extensions.
- **Oppgave 5.4:** Write a function that lists all books that were not returned, including the book title and the borrowe

*(Summary truncated for brevity)*
