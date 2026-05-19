# SG Graphics Website
## How to Run (Step by Step for Beginners)

### STEP 1 — Install Python
Download from: https://www.python.org/downloads/
During install, CHECK the box that says "Add Python to PATH"

### STEP 2 — Open a terminal / command prompt
- Windows: Press Windows key → type "cmd" → press Enter
- Mac: Press Cmd+Space → type "terminal" → press Enter

### STEP 3 — Go to this folder
Type this in the terminal (replace the path with where you saved the folder):
  cd C:\Users\YourName\Desktop\sg_graphics

### STEP 4 — Install the required packages (only once)
  pip install -r requirements.txt

### STEP 5 — Run the website
  python app.py

### STEP 6 — Open in browser
Go to:  http://127.0.0.1:5000

---

## Admin Login
Visit: http://127.0.0.1:5000/login
Password: SGgraphics2025

To change the password, open app.py and find:
  ADMIN_PASSWORD = "SGgraphics2025"
Change it to anything you like.

---

## Your WhatsApp number is already set to: +91 7005040437
To change it, open app.py and find the WA_NUMBER line.

---

## Features
- Upload images to 4 categories
- Edit prices anytime (admin only)
- Delete images (admin only)
- 5 background themes (admin only)
- WhatsApp chat button for customers
- Images saved permanently on your computer
