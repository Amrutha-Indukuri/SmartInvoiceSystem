
import openpyxl
import os

# Smart Invoice Processing System

def main():

    # Get invoice details
    invoice_number = input("Enter invoice number: ").strip()

    if invoice_number == "":
        print("Error: Invoice number cannot be empty!")
        return

    vendor_name = input("Enter vendor name: ").strip()

    if vendor_name == "":
        print("Error: Vendor name cannot be empty!")
        return

    invoice_date = input("Enter invoice date (DD-MM-YYYY): ").strip()

    if invoice_date == "":
        print("Error: Invoice date cannot be empty!")
        return

    # Validate invoice amount
    try:
        invoice_amount = float(input("Enter invoice amount: "))

        if invoice_amount <= 0:
            print("Error: Invoice amount must be greater than zero!")
            return

    except ValueError:
        print("Error: Please enter a valid numeric amount!")
        return

    # Excel file location
    file_path = "data/invoices.xlsx"

    os.makedirs("data", exist_ok=True)

    # Open existing Excel file or create a new one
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

    # Check for duplicate invoice number
    for row in sheet.iter_rows(min_row=2, values_only=True):

        existing_invoice_number = row[0]

        if existing_invoice_number == invoice_number:
            print("Error: Invoice number already exists!")
            return

    # Save new invoice
    sheet.append([
        invoice_number,
        vendor_name,
        invoice_date,
        invoice_amount
    ])

    workbook.save(file_path)

    print("\nInvoice saved successfully!")

    # Display invoice details
    print("\n========== INVOICE DETAILS ==========")
    print("Invoice Number:", invoice_number)
    print("Vendor Name:", vendor_name)
    print("Invoice Date:", invoice_date)
    print(f"Invoice Amount: Rs. {invoice_amount:.2f}")
    print("=====================================")


if __name__ == "__main__":
    main()
