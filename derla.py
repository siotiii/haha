while True:
    print("CHOICES IN FIRST SEMESTER")
    print("[ P ]  - PRELIM")
    print("[ M ]  - MIDTERM")
    print("[ F ]  - FINALS")
    print("[ E ]  - EXIT")

    quar = input("Enter your choices (P/M/F): ").upper()

    if quar == "P":
        while True:
            if quar == "P":
                print("PRELIM")
                print("=" * 65)
                print("PYTHON TUTORIAL IN PROGRAMMING")
                print("=" * 65)

                print("FUNDAMENTALS OF PROGRAMMING")
                print("[1] - INTRODUCTION TO PROGRAMMING")
                print("[2] - PYTHON BASIC SYNTAX")
                print("[3] - PRINTING OUTPUT")
                print("[4] - PYTHON COMMENTS")
                print("[5] - VARIABLES, CONSTANTS, AND DATA TYPES")
                print("[6] - BASIC DATA TYPES IN PYTHON")
                print("[7] - ARITHMETIC OPERATORS AND EXPRESSIONS")
                print("[8] - BASIC INPUT AND OUTPUT IN PYTHON")
                print(" [X] BACK TO MAIN MENU")

                raw = input("Enter your choices: ").strip().upper()
                if raw == "X":
                    print("\n" * 2)
                    break
                if not raw.isdigit():
                    print("\nInvalid choice! Please select 1, 2, 3, 4, 5, 6, 7, 8, or X.\n")
                    continue
                choice = int(raw)
                if choice == 1:
                    print("INTRODUCTION TO PROGRAMMING")
                    print("""WHAT IS PROGRAMMING LANGUAGE

A programming language is a special language
that computers understand and use to perform
tasks.

WHAT IS PYTHON PROGRAMMING

-Python is a widely-used programming language
that was created by Guido van Rossum in 1991.

-A dutch software engineer best known for
creating the Python programming language in 1991

-He designed Python with the goal of making
programming simple, readable, and easy to learn while
remaining powerful enough for professional software development.

-Python is a high-level, interpreted, and
general-purpose programming language designed
to be simple, readable, and easy to learn.

WHY LEARN PYTHON?

1. Simple and easy to learn - Great for beginners
2. Readable syntax Code looks almost like English
3. Versatile – Used in many fields (AI, web, automation, games, etc.)
4. Huge community – Lots of support, tutorials, and libraries

WHAT DO YOU NEED TO START PYTHON PROGRAMMING ?

-PROFESSIONAL IDES / CODE EDITORS
-PyCharm (by JetBrains)
-VS Code(Visual Studio Code)
-Jupyter Notebook / JupyterLab""")

                    while True:
                        back = input("\n Select [X] to return to the main list: ").upper()
                        if back == "X":
                            print("\n" * 2)
                            break
                        else:
                            print(" Invalid input. Please enter 'X' to return.")

                elif choice == 2:
                    print("PYTHON BASIC SYNTAX")
                    print("""WHAT IS PYTHON SYNTAX

Syntax refers to the set of rules that tells
us how to correctly write a program in Python.

PYTHON SYNTAX

1. Python is Case-Sensitive
Python treats uppercase and lowercase letters differently.
2. Indentation Unlike other programming languages,
Python uses indentation (spaces) to define blocks of code.""")

                    while True:
                        back = input("\n Select [X] to return to the main list: ").upper()
                        if back == "X":
                            print("\n" * 2)
                            break
                        else:
                            print(" Invalid input. Please enter 'X' to return.")

                elif choice == 3:
                    print("PRINTING OUTPUT")
                    print("he print() function displays information on the screen")
                    print("Syntax: print(value)")
                    print("print – the function that displays output.")
                    print("() – parentheses that contain the information to be displayed.")
                    print("() – parentheses that containthe information to be displaye")
                    print("PRINTING TEXT")
                    print(" Text (also called a string) must be enclosed in quotation marks.")
                    print("PRINTING NUMBERS")
                    while True:
                        back = input("\n Select [X] to return to the main list: ").upper()
                        if back == "X":
                            print("\n" * 2)
                            break
                        else:
                            print(" Invalid input. Please enter 'X' to return.")

                elif choice == 4:
                    print("PRINTING OUTPUT")
                    print("he print() function displays information on the screen")
                    print("Syntax: print(value)")
                    print("print – the function that displays output.")
                    print("() – parentheses that contain the information to be displayed.")
                    print("() – parentheses that containthe information to be displaye")
                    print("PRINTING TEXT")
                    print(" Text (also called a string) must be enclosed in quotation marks.")
                    print("PRINTING NUMBERS")
                    print(" You can print numbers directly without quotation marks.")
                    while True:
                        back = input("\n Select [X] to return to the main list: ").upper()
                        if back == "X":
                            print("\n" * 2)
                            break
                        else:
                            print(" Invalid input. Please enter 'X' to return.")

                elif choice == 5:
                    print("VARIABLES, CONSTANTS, AND DATA TYPES")
                    print("""WHAT IS A VARIABLE?

A variable is a named storage location used to
keep data in a program. The value of a variable
can change while the program is running.

Example: a, b, c, age, name

VARIABLE NAMING RULES:
-A variable can have a short name (like x and y)
or a more descriptive name (age, carname, total_volume).
-A variable name must start with a letter or the
underscore character.
-A variable name cannot start with a number.

VARIABLE NAMING RULES:
Variable names are case-sensitive

age         AGE
18      ≠   25
(age and AGE are two different variables)

ASSIGNED VALUE TO VARIABLE
-In programming, we store data in variables.
We assign a value to a variable using the = (assignment operator)

first_name       =       "John"
    ↑                       ↑
VARIABLE NAME             VALUE

OUTPUT VARIABLES
-The Python print() function is often used to output variables.
-In the print() function, you output multiple variables,
separated by a comma:
a = "I"
b = "LOVE"
c = "CCST"
print(a, b, c)
>>

I LOVE CCST

-In the print() function, you output multiple variables,
separated by a +:
x = "I"
y = "LOVE"
z = "CCST"
print(x + y + z)
>>

I LOVE CCST""")
                    while True:
                        back = input("\n Select [X] to return to the main list: ").upper()
                        if back == "X":
                            print("\n" * 2)
                            break
                        else:
                            print(" Invalid input. Please enter 'X' to return.")

                elif choice == 6:
                    print("BASIC DATA TYPES IN PYTHON")
                    print("""DATA TYPES
-Data types are categories that tell Python
what kind of data a variable stores. They determine
the type of value a variable can hold and what operations
can be performed on that value.

123          int                Whole number (no decimal part.)
(Integer numbers)        examples: 10, 25, -7, 100
3.14         float              Numbers with decimal point
(Decimal numbers)        examples: 12.5, 3.4, -0.001, 2,0
" "          str                Text or characters inside quotes.
(String or text)         examples: "Hello", "Juan", "CCST"
T/F         bool                Represent on of two values: True or False
(Boolean values)         examples: True oe False

VARIABLE        VALUE       DATA TYPE         DESCRIPTION
name            "Maria"     str (string)      Stores text inside quotes.
age             20          int (integer)     Stores whole numbers.
grade           89.5        float (decimal)   Stores numbers with decimal points.
is_enrolled     True        bool (boolean)    Stores True or False values.""")

                    while True:
                        back = input("\n Select [X] to return to the main list: ").upper()
                        if back == "X":
                            print("\n" * 2)
                            break
                        else:
                            print(" Invalid input. Please enter 'X' to return.")

                elif choice == 7:
                    print("ARITHMETIC OPERATORS AND EXPRESSIONS")
                    print("""WHAT ARE ARITHMETIC OPERATORS?
Arithmetic operators are symbols used to perform mathematical calculations on numbers. They work the same way as the operators used in everyday mathematics.

Operators / description
+  = addition - adds two values .
-   = subtraction -  subtracts the second value  from the first
*  = Multiple  - multiplies two values.""")

                    print("""WHAT ARE ARITHMETIC OPERATORS?
Arithmetic operators are symbols used to perform mathematical calculations on numbers. They work the same way as the operators used in everyday mathematics.

Operators    description
+         addition  - adds two values .
-         subtraction -  subtracts the second value  from the first
*         Multiple  - multiplies two values.
/         Division (float) – Divides two values and returns a decimal.
//        Floor Division – Divides two values and returns the whole number part.
%         Modulus Returns the remainder of the division.
**        Exponentiation – Raises the first value to the power of the second.""")

                    print("""EXPRESSIONS IN PYTHON
-An expression is a combination of values, variables,
and operators that evaluates to a result.""")

                    print("""EXPRESSIONS IN PYTHON
Python follows the order of operations (PEMDAS):
PEMDAS (Order of Operations)
P Parentheses               First
E Exponents                   |
M Multiplication              |
D Division                    |
A Addition                    ↓      
S Subtraction                Last""")

                    while True:
                        back = input("\n Select [X] to return to the main list: ").upper()
                        if back == "X":
                            print("\n" * 2)
                            break
                        else:
                            print(" Invalid input. Please enter 'X' to return.")

                elif choice == 8:
                    print("BASIC INPUT AND OUTPUT IN PYTHON")
                    print("""ACCEPTING USER INPUT
Purpose of input in programming
Real-life analogies (e.g., asking for a user's name and
responding)

ACCEPTING USER INPUT
name = input("Enter your name; ")
age  = input("Enter your age: ")
* Using input() function
* Syntax: variable = input("Prompt message: ")
* All input is string type by default""")

                    print("""FORMATTING OUTPUT Using comma , in print():
name = input("Enter your name; ")
age  = input("Enter your age: ")
print("Name: ", name)
print("Age: ", age)""")

                    print("""CONVERTING INPUT TO OTHER DATA TYPES
B. Float Input (for decimal numbers)
grade = float(input("Enter your grade: "))
print(f"Your grade is {grade}")""")

                    print("""CONVERTING INPUT TO OTHER DATA TYPES
C. Boolean Input (True or False using conditions)
answer = input("Are you a student? (yes/no): ")
is_student = answer.lower() == "yes"
print("Student status:", is_student)""")
                    while True:
                        back = input("\n Select [X] to return to the main list: ").upper()
                        if back == "X":
                            print("\n" * 2)
                            break
                        else:
                            print(" Invalid input. Please enter 'X' to return.")

                else:
                    print("\nInvalid choice! Please select 1, 2, 3, 4, 5, 6, 7, 8, or X.\n")

    elif quar == "M":
        while True:
            print("MIDTERM")
            print("=" * 65)
            print("PYTHON TUTORIAL IN PROGRAMMING")
            print("=" * 65)

            print("[1] - CONDITIONAL STATEMENTS IN PYTHON")
            print("[2] - LOGICAL OPERATORS")
            print("[X] - BACK TO MAIN MENU")

            raw = input("Enter your choices: ").strip().upper()
            if raw == "X":
                print("\n" * 2)
                break
            if not raw.isdigit():
                print("\nInvalid choice! Please select 1, 2, or X.\n")
                continue
            choice2 = int(raw)

            if choice2 == 1:
                print("CONDITIONAL STATEMENTS IN PYTHON")
                print("""2. introduction to conditional statements
a condition statement allows a program to make decisions based on
whether a condition is true or false
example:
age = 18
if age >= 18:
    print("You are an adult")

3. Relational Operators
also called comparison operators, are used to compare two values.
The result is always either True or False.
Summary of Operators

Operator    Meaning                     Example     Result
  ==        Equal to                    10 == 10    True
  !=        Not equal to                10 != 5     True
  >         Greater than                10 > 5      True
  <         Less than                   5 < 10      True
  >=        Greater than or equal to    10 >= 10    True
  <=        Less than or equal to       5 <= 10     True

example;
score = 85
print(score >= 75)
output
TRUE

4. The if statement
The if statement executes a block  of  code  only when a condition is true.

age = 20
if age >= 18:
    print("You are adult.")

5. If- else statement.
The else statement provides an alternative  when the if condition is false.

score = 60
if score >= 75:
    print("passed")
else:
    print("failed")

6. The if-elif-else Statement
The elif statement is used when there are multiple conditions
to evaluate. Python checks each condition from top to bottom
and executes the first condition that is True.

score = 85
if score >= 90:
    print("Excellent")
elif score >= 80:
    print("Very Good")
elif score >= 75:
    print("Passed")
else:
    print("Failed")

NESTED CONDITION IN PYTHON
A nested condition id a condition inside another condition

if condition1:              ← First condition checked.
    if condition2:
        # block of code     → Second condition is checked only if the first
                              condition id True.
    else:
        # block of code
else:
    # block of code         ← This runs if the first condition id false.""")

                while True:
                    back = input("\n Select [X] to return to the main list: ").upper()
                    if back == "X":
                        print("\n" * 2)
                        break
                    else:
                        print(" Invalid input. Please enter 'X' to return.")

            elif choice2 == 2:
                print("LOGICAL OPERATORS")
                print("""PYTHON LESSON: LOGICAL OPERATORS

What Are Logical Operators?
-Logical operators are used to combine or reverse conditions in a Python program.
They are commonly used with if, elif, and else.

Python has three logical operators:
 Operator                         Meaning
   and                  Both conditions must be True
   or                   At least one condition must be True
   not                  Reverses the result

The and Operator
-The and operator returns True only when ALL conditions are True.

example
age = 20
has_id = True
if age >= 18 and has_id:
    print("You are allowed to enter.")
else:
    print("You are not allowed to enter.")

Truth Table - and
Condition A       Condition B    A and B
True              True            True
True              False           False
False             True            False
False             False           False
Easy way to remember:
AND = KAILANGAN LAHAT TRUE


Truth Table - or
Condition A          Condition B          A or B
  True                  True               True
  True                  False              True
  False                 True               True
  False                 False              False
Easy way to remember: OR = KAHIT ISA LANG TRUE

The not Operator
-The not operator reverses the result of a condition.
python
True → False
False → True

Example:
is_raining = False
if not is_raining:
    print("You can go outside.")
else:
    print("Bring an umbrella.")

Explanation:
1 is_raining = False
2 not is_raining
3 not False = True
4 Output: You can go outside.

Truth Table - not
Condition      not Condition
True           False
False          True
Easy way to remember:
NOT = BALIKTARIN ANG RESULT""")

                while True:
                    back = input("\n Select [X] to return to the main list: ").upper()
                    if back == "X":
                        print("\n" * 2)
                        break
                    else:
                        print(" Invalid input. Please enter 'X' to return.")

            else:
                print("\nInvalid choice! Please select 1, 2, or X.\n")

    elif quar == "F":
        while True:
            print("FINALS")
            print("=" * 65)
            print("PYTHON TUTORIAL IN PROGRAMMING")
            print("=" * 65)

            print("[1] - INTRODUCTION TO ITERATION AND LOOPS")
            print("[X] - BACK TO MAIN MENU")

            raw = input("Enter your choices: ").strip().upper()
            if raw == "X":
                print("\n" * 2)
                break
            if not raw.isdigit():
                print("\nInvalid choice! Please select 1 or X.\n")
                continue
            choice3 = int(raw)

            if choice3 == 1:
                print("INTRODUCTION TO ITERATION AND LOOPS")
                print("""Introduction to Iteration
Iteration means repeating a process.
In programming, it means repeatedly executing a set of instructions.
Each repetition  is called an iteration.

for number in range(3):
    print("Welcome to Python!")

1. Welcome to Python
2. Welcome to Python
3. Welcome to Python
The print() instruction executes once during each iteration.

-Iteration allows a program to perform the same task multiplw times.
without a loop, instructions must be written repeatedly:

Without a loop:
print("Study Python")
print("Study Python")
print("Study Python")
print("Study Python")

Using a loop:
for number in range(4):
    print("Study Python")

-Both program produce the same output, but the loop makes the program shorter and easier to modify.
To repeat the message 100 times, change 4 to 100

Types of loops in python
Python has two main types.

for loop
-Repeats instructions for each item in a sequence.
Useful when the number of repetitions is known.
for number in range(3):
    print("Hello!")
1 Hello! → 2 Hello! → 3 Hello!

while loop
-Repeats instructions while a condition is True.
Useful when repetition depends on a condition.
count = 1
while count <= 3:
    print("Hello!")
    count += 1
Check condition → Repeat

Both examples print Hello! three times.

Python for Loop
Syntax
for variable in sequence: statement(s)
variable: receives each item
sequence: items to loop through
Indented statements: the loop body

Example code
for number in range(4):
    print("Study Python")
This loop prints Study Python four times.

Use a colon 🙂) after the loop header and indent the loop body.


Python while loop
Syntax
while condition:
    statement(s)
condition: checked before each iteration
Indented statements: run while the condition is True.

Example Code
count = 1
while count <= 5:
    print(count)
    count += 1
This loop prints the numbers 1 to 5.

count += 1 increases count by 1 each iteration.
When count becomes 6, the condition is False and the loop stops.""")

                while True:
                    back = input("\n Select [X] to return to the main list: ").upper()
                    if back == "X":
                        print("\n" * 2)
                        break
                    else:
                        print(" Invalid input. Please enter 'X' to return.")

            else:
                print("\nInvalid choice! Please select 1 or X.\n")

    elif quar == "E":
        break

    else:
        print("\n Invalid choice! Please select P, M, F, or E.\n")