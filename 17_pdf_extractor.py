import fitz
import os

def extract_pdf():
    file_path = input("Enter PDF file path: ")

    if not os.path.exists(file_path):
        print("Error: File not found!")
        return

    try:
        document = fitz.open(file_path)

        total_pages = len(document)
        extracted_text = ""

        print("\nExtracting PDF content...")

        for page_number, page in enumerate(document, start=1):
            text = page.get_text()
            extracted_text += text + "\n"

            print(f"Processed page {page_number}")

        word_count = len(extracted_text.split())

        print("\n===== PDF ANALYSIS =====")
        print("File:", os.path.basename(file_path))
        print("Total pages:", total_pages)
        print("Total words:", word_count)

        output_file = "extracted_text.txt"

        with open(output_file, "w", encoding="utf-8") as file:
            file.write(extracted_text)

        print("\nText successfully extracted!")
        print("Saved as:", output_file)

        search_term = input("\nEnter a word to search for: ")

        if search_term:
            matches = extracted_text.lower().count(search_term.lower())
            print(f"'{search_term}' appears {matches} times.")

        document.close()

    except Exception as error:
        print("An error occurred:", error)


extract_pdf()