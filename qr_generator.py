import qrcode
from PIL import Image

def get_user_input(prompt):
    """Get user input and ensure it's not blank."""
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        else:
            print("❌ Input cannot be blank. Please try again.")

def get_color_input(color_type):
    """Get color input from user with validation."""
    valid_colors = ['red', 'blue', 'green', 'black', 'white', 'yellow', 'purple', 'orange', 'pink', 'cyan']
    while True:
        color = input(f"Enter {color_type} color ({', '.join(valid_colors)}): ").strip().lower()
        if color in valid_colors:
            return color
        else:
            print(f"❌ Invalid color. Please choose from: {', '.join(valid_colors)}")

def generate_qr_code():
    """Main function to generate QR code."""
    print("=" * 50)
    print("Welcome to QR Code Generator!")
    print("=" * 50)
    
    try:
        # Get user inputs
        data = get_user_input("Enter URL or text to encode: ")
        filename = get_user_input("Enter filename (without .png): ")
        qr_color = get_color_input("QR code")
        bg_color = get_color_input("background")
        
        # Create QR code instance
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        
        # Add data and generate the QR code
        qr.add_data(data)
        qr.make(fit=True)
        
        # Create image with custom colors
        img = qr.make_image(fill_color=qr_color, back_color=bg_color)
        
        # Save the image
        output_filename = f"{filename}.png"
        img.save(output_filename)
        
        print("\n" + "=" * 50)
        print(f"✅ Success! {output_filename} has been generated.")
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    generate_qr_code()
