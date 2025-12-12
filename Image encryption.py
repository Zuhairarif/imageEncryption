from tkinter import *
from tkinter import filedialog

# Create the main window
root = Tk()

def encrypt_image():
    file1 = filedialog.askopenfile(mode='r', filetype=[('jpg file', '*.jpg')])
    if file1 is not None:
        # Get the file name and the key
        file_name = file1.name
        key = entry1.get(1.0, END).strip()  # Use strip() to remove any extra newlines
        print(file_name, key)

        # Open the file in binary read mode
        with open(file_name, 'rb') as fi:
            image = fi.read()

        # Convert image to a byte array and encrypt it
        image = bytearray(image)
        for index, values in enumerate(image):
            image[index] = values ^ int(key)

        # Write the encrypted image back to the file
        with open(file_name, 'wb') as fi1:
            fi1.write(image)

# Create the encrypt button
b1 = Button(root, text="encrypt", command=encrypt_image)
b1.place(x=70, y=10)

# Create the text input for the encryption key
entry1 = Text(root, height=1, width=10)
entry1.place(x=50, y=50)

# Run the main loop
root.mainloop()
