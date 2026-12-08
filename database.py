
import sqlite3
import os


DATABASE_PATH = "data/invoices.db"


def create_database():

    os.makedirs("data", exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS invoices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_number TEXT UNIQUE,
        vendor_name TEXT,
        invoice_date TEXT,
        invoice_amount REAL
    )
    """)

    connection.commit()
    connection.close()


def save_invoice(invoice_number, vendor_name, invoice_date, invoice_amount):

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    try:
        cursor.execute("""
        INSERT INTO invoices
        (invoice_number, vendor_name, invoice_date, invoice_amount)
        VALUES (?, ?, ?, ?)
        """, (invoice_number, vendor_name, invoice_date, invoice_amount))

        connection.commit()
        return True, "Invoice saved successfully!"

    except sqlite3.IntegrityError:
        return False, "Invoice already exists!"

    finally:
        connection.close()


def save_pdf_details(details):

    if "Not found" in details.values():
        return False, "Some invoice details are missing!"

    try:
        amount = float(
            details["Invoice Amount"].replace(",", "")
        )

        return save_invoice(
            details["Invoice Number"],
            details["Vendor Name"],
            details["Invoice Date"],
            amount
        )

    except ValueError:
        return False, "Invalid invoice amount!"


def get_all_invoices():

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
    SELECT id, invoice_number, vendor_name,
           invoice_date, invoice_amount
    FROM invoices
    ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records


if __name__ == "__main__":

    create_database()
    print("Database is ready!")
