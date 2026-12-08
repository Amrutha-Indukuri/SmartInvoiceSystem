
# Smart Invoice Processing System

## Project Overview

Smart Invoice Processing System is a Python-based application that automates invoice data extraction and management.

Users can upload PDF invoices, extract important invoice information, store records in an SQLite database, and view invoice statistics through an interactive dashboard.

## Features

- Upload PDF invoices.
- Extract invoice number, vendor name, invoice date and total amount.
- Validate extracted invoice information.
- Store invoice records in SQLite.
- Detect duplicate invoice numbers.
- View invoice statistics and charts.
- Search invoice records.
- Download invoice records as CSV.

## Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- PyMuPDF
- OpenPyXL

## Project Structure

```text
SmartInvoiceSystem/
│
├── app.py
├── main.py
├── pdf_reader.py
├── database.py
├── process_pdf.py
├── save_pdf_invoice.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── data/
    └── uploads/
```

## Installation

1. Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder.

```bash
cd SmartInvoiceSystem
```

3. Install dependencies.

```bash
python -m pip install -r requirements.txt
```

4. Run the application.

```bash
python -m streamlit run app.py
```

## How It Works

1. The user uploads a PDF invoice.
2. PyMuPDF extracts text from the PDF.
3. Regular expressions identify invoice details.
4. Extracted information is validated.
5. SQLite stores the invoice records.
6. Streamlit displays invoice information and dashboard statistics.

## Future Improvements

- Support scanned invoices using OCR.
- Extract more invoice fields.
- Export reports to Excel and PDF.
- Add user authentication.
- Deploy the application online.

## Author

BTech Information Technology Student
