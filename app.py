
import os
import uuid
import pandas as pd
import streamlit as st

from pdf_reader import read_pdf, extract_invoice_details
from database import create_database, save_pdf_details, get_all_invoices


# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Smart Invoice System",
    page_icon="📄",
    layout="wide"
)

create_database()

st.title("📄 Smart Invoice Processing System")
st.caption("Upload, extract, store and analyse invoice information.")

st.sidebar.title("Smart Invoice System")
page = st.sidebar.radio(
    "Navigation",
    ["Upload Invoice", "Dashboard"]
)


# -------------------------------
# UPLOAD INVOICE PAGE
# -------------------------------

if page == "Upload Invoice":

    st.header("Upload an Invoice")

    uploaded_file = st.file_uploader(
        "Choose a PDF invoice",
        type=["pdf"],
        help="Upload a PDF containing invoice details."
    )

    if uploaded_file is not None:

        st.info(f"Selected file: {uploaded_file.name}")

        if st.button("Process Invoice", type="primary"):

            os.makedirs("data/uploads", exist_ok=True)

            unique_name = f"{uuid.uuid4().hex}.pdf"
            file_path = os.path.join("data/uploads", unique_name)

            try:
                with open(file_path, "wb") as file:
                    file.write(uploaded_file.getvalue())

                with st.spinner("Reading and processing your invoice..."):

                    extracted_text = read_pdf(file_path)

                    if not extracted_text.strip():
                        st.error(
                            "No readable text was found in this PDF. "
                            "It may be a scanned document."
                        )
                    else:
                        details = extract_invoice_details(extracted_text)

                        st.subheader("Extracted Invoice Details")

                        col1, col2 = st.columns(2)

                        with col1:
                            st.write("**Invoice Number**")
                            st.write(details["Invoice Number"])

                            st.write("**Vendor Name**")
                            st.write(details["Vendor Name"])

                        with col2:
                            st.write("**Invoice Date**")
                            st.write(details["Invoice Date"])

                            st.write("**Invoice Amount**")
                            st.write(details["Invoice Amount"])

                        success, message = save_pdf_details(details)

                        if success:
                            st.success(message)
                            st.balloons()
                        else:
                            st.error(message)

            except Exception as error:
                st.error(f"Unable to process this PDF: {error}")

            finally:
                if os.path.exists(file_path):
                    os.remove(file_path)


# -------------------------------
# DASHBOARD PAGE
# -------------------------------

elif page == "Dashboard":

    st.header("Invoice Dashboard")

    records = get_all_invoices()

    if records:

        df = pd.DataFrame(
            records,
            columns=[
                "ID",
                "Invoice Number",
                "Vendor Name",
                "Invoice Date",
                "Invoice Amount"
            ]
        )

        total_invoices = len(df)
        total_amount = df["Invoice Amount"].sum()
        total_vendors = df["Vendor Name"].nunique()
        average_amount = df["Invoice Amount"].mean()

        st.subheader("Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Invoices", total_invoices)
        col2.metric("Total Amount", f"₹{total_amount:,.2f}")
        col3.metric("Total Vendors", total_vendors)
        col4.metric("Average Invoice", f"₹{average_amount:,.2f}")

        st.divider()

        st.subheader("Invoice Records")

        search = st.text_input(
            "Search by invoice number or vendor"
        )

        filtered_df = df[
            df["Invoice Number"].astype(str).str.contains(
                search, case=False, na=False
            )
            |
            df["Vendor Name"].astype(str).str.contains(
                search, case=False, na=False
            )
        ]

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Invoice Records as CSV",
            data=filtered_df.to_csv(index=False).encode("utf-8"),
            file_name="invoice_records.csv",
            mime="text/csv"
        )

        st.divider()

        st.subheader("Invoice Amount by Vendor")

        vendor_data = (
            df.groupby("Vendor Name")["Invoice Amount"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(vendor_data)

    else:
        st.info(
            "No invoices found yet. Upload your first invoice "
            "to view dashboard statistics."
        )
