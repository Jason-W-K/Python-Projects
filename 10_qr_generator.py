
import qrcode
import os
from datetime import datetime

# Create folder for saving QR codes
SAVE_FOLDER = "Generated_qr"
os.makedirs(SAVE_FOLDER, exist_ok=True)


# Function to generate and save QR code
def generate_qr(data, filename):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    path = os.path.join(SAVE_FOLDER, filename)
    img.save(path)

    print("QR code saved:", path)


# Main function
def main():

    print("====== QR CODE GENERATOR ======")
    print("1. Website URL")
    print("2. Text message")
    print("3. Contact information")

    choice = input("Select option: ")

    if choice == "1":
        data = input("Enter website URL: ")
        filename = "website_qr.png"

    elif choice == "2":
        data = input("Enter text message: ")
        filename = "message_qr.png"

    elif choice == "3":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email address: ")

        data = f"MECARD:N:{name};TEL:{phone};EMAIL:{email};;"
        filename = "contact_qr.png"

    else:
        print("Invalid selection!")
        return

    # Check whether input is empty
    if not data.strip():
        print("Input cannot be empty!")
        return

    # Generate QR code
    generate_qr(data, filename)

    print("Generation completed at:", datetime.now())


# Program execution starts here
if __name__ == "__main__":
    main()
