# Loan EMI Calculator

A beginner-friendly Loan Equated Monthly Instalment (EMI) Calculator built with Python Flask, HTML, CSS and JavaScript.

## Features
- Calculate monthly EMI using loan amount, annual interest rate and tenure.
- Supports tenure in years or months.
- Displays principal, total interest and total repayment.
- Generates a month-wise amortization schedule.
- Exports the schedule as a CSV file.
- Validates user input on the server.

## Requirements
- Python 3.9 or later
- pip

## Setup and run (Windows PowerShell)
1. Extract `Loan_EMI_Calculator.zip`.
2. Open PowerShell or the VS Code terminal.
3. Change directory to the project folder, for example:
   `cd path\to\Loan_EMI_Calculator`
4. Create a virtual environment:
   `py -m venv venv`
5. Activate it:
   `.\venv\Scripts\Activate.ps1`
   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.
6. Install dependencies:
   `pip install -r requirements.txt`
7. Start the application:
   `python app.py`
8. Open `http://127.0.0.1:5000` in your browser.
9. To stop the server, press `Ctrl + C` in the terminal.

## Run again after closing VS Code
Open the project folder again, open a terminal, activate the environment and run:
`.\venv\Scripts\Activate.ps1`
`python app.py`

## EMI formula
For principal P, monthly interest rate r and number of monthly instalments n:

EMI = P × r × (1+r)^n / ((1+r)^n − 1)

If the annual interest rate is zero, EMI = P / n. The monthly rate is annual rate divided by 12 × 100.

## Project structure
See the SRS documentation for the file tree, requirements, interfaces, constraints and test cases.

> This is an educational estimation tool, not a lender quotation. It does not include processing fees, insurance, taxes or variable-rate changes.
