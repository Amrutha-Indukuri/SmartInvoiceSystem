
from pdf_reader import read_pdf, extract_invoice_details
from database import create_database, save_pdf_details


def main():

    create_database()

    file_path = "data/uploads/sample_invoice.pdf"

    text = read_pdf(file_path)

    details = extract_invoice_details(text)

    print("\n========== EXTRACTED INVOICE DETAILS ==========")

    for key, value in details.items():
        print(key, ":", value)

    print("\n========== SAVING TO DATABASE ==========")

    save_pdf_details(details)


if __name__ == "__main__":
    main()
