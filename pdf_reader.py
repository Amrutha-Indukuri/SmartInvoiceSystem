
import pymupdf
import re


def read_pdf(file_path):

    document = pymupdf.open(file_path)

    extracted_text = ""

    try:
        for page in document:
            extracted_text += page.get_text()
    finally:
        document.close()

    return extracted_text


def extract_invoice_details(text):

    invoice_number = re.search(
        r"Invoice Number:\s*(.+)", text
    )

    vendor_name = re.search(
        r"Vendor Name:\s*(.+)", text
    )

    invoice_date = re.search(
        r"Invoice Date:\s*(.+)", text
    )

    invoice_amount = re.search(
        r"Total Amount:\s*([\d,.]+)", text
    )

    details = {
        "Invoice Number": invoice_number.group(1).strip() if invoice_number else "Not found",
        "Vendor Name": vendor_name.group(1).strip() if vendor_name else "Not found",
        "Invoice Date": invoice_date.group(1).strip() if invoice_date else "Not found",
        "Invoice Amount": invoice_amount.group(1).strip() if invoice_amount else "Not found"
    }

    return details


if __name__ == "__main__":

    file_path = "data/uploads/sample_invoice.pdf"

    text = read_pdf(file_path)

    details = extract_invoice_details(text)

    print("\n========== EXTRACTED INVOICE DETAILS ==========")

    for key, value in details.items():
        print(key, ":", value)

    print("================================================")
