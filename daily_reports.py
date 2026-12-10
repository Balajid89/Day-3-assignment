from datetime import datetime
import pyautogui
import time 
import pyperclip

#safety setup

pyautogui.FAILSAFE = True  # Enable fail-safe feature
pyautogui.PAUSE = 0.5  # Set a pause between actions

def open_app_spotlight(safari: str = "safari"):
    print(f"Opening {safari}...")
    pyautogui.hotkey('command', 'space')  # Open Spotlight Search
    time.sleep(1)  # Wait for 1 second
    pyautogui.typewrite(safari)  # Type the app name to search
    time.sleep(1)  # Wait for 1 second
    pyautogui.press('enter')  # Press Enter to open the app
    time.sleep(3)  # Wait for the app to open

def fetch_website_data(url: str = "https://www.bahrainweather.gov.bh"):
    print(f"Opening the website: {url}...")
    pyautogui.typewrite(url)  # Type the website URL
    time.sleep(1)  # Wait for 1 second
    pyautogui.press('enter')  # Press Enter to navigate to the website
    time.sleep(3)  # Wait for the website to load

    print("Copying the full data of the website...")
    pyautogui.hotkey('command', 'a')  # Select all text
    time.sleep(1)  # Wait for 1 second
    pyautogui.hotkey('command', 'c')  # Copy the selected text
    time.sleep(1)  # Wait for 1 second
    copied_text = pyperclip.paste()  # Get the copied text from clipboard
    return copied_text

def create_excel_report(data: str, filename: str = "daily_report.xlsx"):
    print("Creating the report...")
    with open(filename, 'w') as file:
        file.write(data)
    print(f"Report saved as {filename}")   

    open_app_spotlight("microsoft excel")
    # press return to open excel
    pyautogui.press('enter')
    time.sleep(3)  # Wait for Excel to open

    #row1   header
    pyautogui.typewrite("Date")
    pyautogui.press('tab')
    pyautogui.typewrite("Data")
    pyautogui.press('enter')    
    time.sleep(1)  # Wait for 1 second

    #ensure the cursor is in the first cell of the second row
    pyautogui.hotkey("command", "left")  # Move to the first row
    pyautogui.press('down')  # Move to the second row

#row2   data
    pyautogui.typewrite(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))  # Type the current date and time
    pyautogui.press('tab')
    pyautogui.typewrite(data)  # Type the copied data   
    pyautogui.hotkey("command", "v")  # Save the Excel file 
    pyautogui.write(comment="Daily report", interval=0.05)  # Type the comment with a slight delay between characters
    pyautogui.hotkey("command", "s")  # Save the Excel file
    pyautogui.press('enter')  # Confirm the save action
    time.sleep(1)  # Wait for 1 second

def create_report(data: str, filename: str = "daily_report.xlsx"):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"Date: {datetime.now():%Y-%m-%d %H:%M:%S}\n")
        file.write(f"Data:\n{data}\n")

    print(f"Report saved as {filename}")


if __name__ == "__main__":
    open_app_spotlight("safari")
    pyautogui.hotkey("command", "l")
    report_data = fetch_website_data()
    create_report(report_data)