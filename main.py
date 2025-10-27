import pandas as pad
import extract
from Transform import clean_text, transform_resume
from load import connect_to_sql, insert_data
from PyPDF2 import PdfReader

def main():
    sql_engine = connect_to_sql()  # your SQL Server connection
    input_file = r"C:\Users\Ananya\OneDrive\Desktop\vs.code\my_resume.pdf"

    # Extract text from PDF
    reader = PdfReader(input_file)
    raw_text = ""
    for page in reader.pages:
        raw_text += page.extract_text() + "\n"

    # Transform resume
    transform_data = transform_resume(raw_text)

    # Insert into SQL
    insert_data(sql_engine, transform_data, "resume")

if __name__ == "__main__":
    main()


