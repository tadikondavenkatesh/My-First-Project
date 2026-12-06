# Software Requirements Specification (SRS)
## Loan EMI Calculator

**Version:** 1.0  
**Prepared for:** Academic Mini Project  
**Application type:** Web application  
**Technology:** Python, Flask, HTML5, CSS3, JavaScript

## 1. Introduction

### 1.1 Purpose
This document specifies the functional and non-functional requirements for the Loan EMI Calculator. The application helps a user estimate the monthly instalment (EMI), total interest and total repayment for a loan.

### 1.2 Scope
The user enters the loan principal, annual interest rate and loan tenure. The system validates the input, calculates the EMI, displays the repayment summary and produces a month-wise amortization schedule. The schedule can be downloaded as a CSV file.

### 1.3 Definitions
- **EMI:** Equated Monthly Instalment paid by a borrower.
- **Principal:** Original amount borrowed.
- **Interest:** Cost charged for borrowing money.
- **Amortization schedule:** Month-wise breakdown of payment, principal, interest and remaining balance.
- **API:** Application Programming Interface.

### 1.4 Intended users
- Students demonstrating a web development project.
- Individuals estimating loan repayments.
- Evaluators testing the application.

## 2. Overall Description

### 2.1 Product perspective
The system is a small client-server web application. A browser displays the interface and JavaScript sends calculation inputs to a Python Flask backend. The backend validates the data and performs the calculation. No database is required because the application does not save personal or loan records.

### 2.2 Product functions
1. Accept loan amount, annual interest rate and tenure.
2. Accept tenure in years or months.
3. Validate the entered values.
4. Calculate monthly EMI.
5. Calculate total interest and total repayment.
6. Generate an amortization schedule.
7. Export the schedule to CSV.

### 2.3 User characteristics
Users should know how to use a web browser and enter numeric values. No specialist financial knowledge is required.

### 2.4 Operating environment
- Windows, macOS or Linux.
- Python 3.9 or later.
- Flask 3.x.
- Modern browser such as Chrome, Edge or Firefox.
- Local development server at `http://127.0.0.1:5000`.

### 2.5 Constraints and assumptions
- Interest is treated as a fixed annual nominal rate divided into monthly periods.
- Tenure is converted to whole months.
- Maximum supported tenure is 600 months.
- Loan amount must be greater than zero.
- Annual interest rate must be between 0% and 100%.
- Fees, taxes, insurance, prepayments and variable interest rates are excluded.
- Results are estimates; lender rounding and repayment rules may differ.

## 3. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | The system shall allow the user to enter a loan amount in INR. |
| FR-02 | The system shall allow the user to enter an annual interest rate. |
| FR-03 | The system shall allow the user to enter tenure in years or months. |
| FR-04 | The system shall reject non-positive loan amounts and tenures. |
| FR-05 | The system shall reject interest rates below 0% or above 100%. |
| FR-06 | The system shall calculate EMI using the standard reducing-balance EMI formula. |
| FR-07 | The system shall handle a 0% interest rate without division by zero. |
| FR-08 | The system shall display EMI, principal, total interest and total payment. |
| FR-09 | The system shall display a month-wise amortization schedule. |
| FR-10 | The system shall allow the user to download the schedule in CSV format. |
| FR-11 | The system shall show a clear error message for invalid input. |

## 4. Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR-01 Usability | Labels and controls shall be clear and understandable. |
| NFR-02 Performance | A normal calculation shall complete within two seconds on a typical computer. |
| NFR-03 Reliability | The backend shall validate inputs before calculating results. |
| NFR-04 Compatibility | The interface shall work in current major desktop and mobile browsers. |
| NFR-05 Responsiveness | The layout shall adapt to smaller screen widths. |
| NFR-06 Maintainability | HTML, CSS, JavaScript and Python logic shall be kept in separate files. |
| NFR-07 Security | The application shall not store user loan data; input shall be validated server-side. |
| NFR-08 Accuracy | Calculations shall use floating-point arithmetic and display monetary values rounded to two decimal places. |

## 5. External Interface Requirements

### 5.1 User interface
The home page shall provide:
- Loan amount input.
- Annual interest rate input.
- Tenure input and Years/Months selector.
- Calculate EMI button.
- Summary cards for EMI, principal, interest and total payment.
- Amortization table and Download CSV button.
- Validation error area.

### 5.2 Software interface
The browser sends a JSON `POST` request to `/calculate`.

Example request:
```json
{
  "principal": 1000000,
  "rate": 8.5,
  "tenure": 20,
  "unit": "years"
}
```

The backend returns a JSON response containing the EMI, totals, tenure in months and schedule rows. Invalid data returns HTTP status 400 with an error message.

### 5.3 Hardware interface
No special hardware is required. A computer or mobile device capable of running a modern browser is sufficient.

## 6. System Design

### 6.1 Architecture
1. **Presentation layer:** `templates/index.html` and `static/style.css`.
2. **Client interaction layer:** `static/script.js` collects input, calls the API and updates the page.
3. **Application layer:** `app.py` validates input and performs EMI and schedule calculations.
4. **Data storage:** Not applicable; the application does not persist records.

### 6.2 EMI calculation
Let:
- P = principal loan amount
- R = annual interest rate in percent
- r = monthly interest rate = R / 1200
- n = number of monthly instalments

For r greater than zero:

`EMI = P × r × (1 + r)^n / ((1 + r)^n - 1)`

For r equal to zero:

`EMI = P / n`

Total interest is the sum of the interest portions in the amortization schedule. Total payment is the sum of all instalments.

### 6.3 File organization
```text
Loan_EMI_Calculator/
│
├── app.py
├── requirements.txt
├── README.md
├── SRS_Documentation.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## 7. Use Case

**Use case:** Calculate loan EMI

- **Primary actor:** User
- **Precondition:** Application is running and the home page is open.
- **Main flow:**
  1. User enters loan amount.
  2. User enters annual interest rate.
  3. User enters tenure and selects years or months.
  4. User clicks Calculate EMI.
  5. System validates the values.
  6. System calculates EMI and amortization schedule.
  7. System displays the summary and schedule.
  8. User may download the schedule as CSV.
- **Alternative flow:** If any value is invalid, the system displays an error and asks the user to correct it.
- **Postcondition:** Results are displayed in the browser; no loan data is saved.

## 8. Testing Requirements

| Test ID | Input / action | Expected result |
|---|---|---|
| TC-01 | ₹10,00,000, 8.5%, 20 years | EMI is approximately ₹8,678. |
| TC-02 | ₹1,20,000, 0%, 12 months | EMI is ₹10,000. |
| TC-03 | Loan amount = 0 | Validation error is displayed. |
| TC-04 | Interest rate = -1% | Validation error is displayed. |
| TC-05 | Tenure = 0 | Validation error is displayed. |
| TC-06 | Tenure = 601 months | Validation error is displayed. |
| TC-07 | Valid values then click Download CSV | CSV schedule is downloaded. |
| TC-08 | Select tenure in months | System interprets tenure as months. |

## 9. Future Enhancements
- Add a comparison of two loan offers.
- Add prepayment and extra EMI support.
- Add charts for principal versus interest.
- Add downloadable PDF reports.
- Add optional user accounts and saved calculations with appropriate security.

## 10. Conclusion
The Loan EMI Calculator provides a simple way to estimate loan repayments. It meets the defined functional and non-functional requirements and is suitable as an academic web application mini project.
