
import openpyxl
import os

from pdf_reader import read_pdf, extract_invoice_details


def save_invoice(details):

    file_path = "data/invoices.xlsx"

    os.makedirs("data", exist_ok=True)

    if os.path.exists(file_path):
        workbook = openpyxl.load_workbook(file_path)
        sheet = workbook.active

    else:
        workbook = openpyxl.Workbook()
        sheet = workbook.active

        sheet.append([
            "Invoice Number",
            "Vendor Name",
            "Invoice Date",
            "Invoice Amount"
        ])

    invoice_number = details["Invoice Number"]

    if invoice_number == "Not found":
        print("Error: Invoice number not found in PDF!")
        return

    # Check for duplicate invoice numbers
    for row in sheet.iter_rows(min_row=2, values_only=True):

        if row[0] == invoice_number:
            print("Error: Invoice already exists!")
            return

    # Save invoice details
    sheet.append([
        details["Invoice Number"],
        details["Vendor Name"],
        details["Invoice Date"],
        float(details["Invoice Amount"].replace(",", ""))
    ])

    workbook.save(file_path)

    print("Invoice successfully saved to Excel!")


# Main program
file_path = "data/uploads/sample_invoice.pdf"

text = read_pdf(file_path)

details = extract_invoice_details(text)

save_invoice(details)
