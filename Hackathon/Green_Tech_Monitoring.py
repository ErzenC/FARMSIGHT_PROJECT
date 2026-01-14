import customtkinter
import csv
import os
import random

customtkinter.set_appearance_mode("Dark")
customtkinter.set_default_color_theme("green")

root = customtkinter.CTk()
root.title("FarmSight")
root.geometry("600x700")  # Increased window size
root.iconbitmap("Farm_Sight_Logo.ico")

# Labels to display moisture, temperature, daylight values, and suggestions
moisture_label = customtkinter.CTkLabel(master=root, text="")
moisture_label.pack(side="right", padx=20, pady=20)

suggestion_label = customtkinter.CTkLabel(master=root, text="")
suggestion_label.pack(side="right", padx=20, pady=20)

# Variable to keep track of testing states
testing_active = False
temperature_active = False
daylight_active = False
ph_active = False

def clear_display():
    moisture_label.configure(text="")
    suggestion_label.configure(text="")

def login():
    clear_display()  # Clear any previous display
    frame.pack_forget()
    
    # Create a new frame for the buttons
    button_frame = customtkinter.CTkFrame(master=root)
    button_frame.pack(side="left", pady=20, padx=20, fill="y")

    # Soil Moisture Testing button
    global start_stop_button
    start_stop_button = customtkinter.CTkButton(master=button_frame, text="Start Soil Moisture Testing", command=start_stop_testing)
    start_stop_button.pack(pady=12, padx=10)

    # Temperature Testing button
    global start_stop_temp_button
    start_stop_temp_button = customtkinter.CTkButton(master=button_frame, text="Start Temperature Testing", command=start_stop_temperature_testing)
    start_stop_temp_button.pack(pady=12, padx=10)

    # Daylight Testing button
    global start_stop_daylight_button
    start_stop_daylight_button = customtkinter.CTkButton(master=button_frame, text="Start Daylight Testing", command=start_stop_daylight_testing)
    start_stop_daylight_button.pack(pady=12, padx=10)

    # pH Testing button
    global start_stop_ph_button
    start_stop_ph_button = customtkinter.CTkButton(master=button_frame, text="Start pH Testing", command=start_stop_ph_testing)
    start_stop_ph_button.pack(pady=12, padx=10)

    # Read CSV and Suggestion button
    button2 = customtkinter.CTkButton(master=button_frame, text="Read Data & Suggest", command=read_data_and_suggest)
    button2.pack(pady=12, padx=10)


def start_stop_testing():
    global testing_active
    clear_display()  # Clear the display when starting or stopping testing
    if testing_active:
        stop_soil_moisture_testing()
    else:
        start_soil_moisture_testing()

def start_soil_moisture_testing():
    global testing_active
    testing_active = True
    start_stop_button.configure(text="Stop Soil Moisture Testing")  # Change button text
    test_soil_moisture()

def stop_soil_moisture_testing():
    global testing_active
    testing_active = False
    start_stop_button.configure(text="Start Soil Moisture Testing")  # Reset button text
    clear_display()  # Clear the displayed values when stopping

def test_soil_moisture():
    global testing_active

    if not testing_active:
        return  # Stop testing if not active

    # Generate a random soil moisture value between realistic levels
    moisture_value = random.uniform(10, 50)  # Typical values for well-watered soil

    # Define the CSV file name for moisture
    filename = "soil_moisture_data.csv"

    # Check if the file exists; if not, create it and write the header
    file_exists = os.path.isfile(filename)

    with open(filename, mode='a', newline='') as file:
        writer = csv.writer(file)
        
        # Write header if file is new
        if not file_exists:
            writer.writerow(["Moisture Value"])
        
        # Write the random moisture value
        writer.writerow([moisture_value])
    
    # Update the label with the latest value
    moisture_label.configure(text=f"Latest Moisture Value: {moisture_value:.2f}%")

    # Schedule the next testing after 10 seconds (10000 milliseconds)
    root.after(10000, test_soil_moisture)

def start_stop_temperature_testing():
    global temperature_active
    clear_display()  # Clear the display when starting or stopping testing
    if temperature_active:
        stop_temperature_testing()
    else:
        start_temperature_testing()

def start_temperature_testing():
    global temperature_active
    temperature_active = True
    start_stop_temp_button.configure(text="Stop Temperature Testing")  # Change button text
    test_temperature()

def stop_temperature_testing():
    global temperature_active
    temperature_active = False
    start_stop_temp_button.configure(text="Start Temperature Testing")  # Reset button text
    clear_display()  # Clear the displayed values when stopping

def test_temperature():
    global temperature_active

    if not temperature_active:
        return  # Stop testing if not active

    # Generate a random temperature value between realistic levels
    temperature_value = random.uniform(10, 35)  # Typical range for ambient temperature

    # Define the CSV file name for temperature
    filename = "temperature_data.csv"

    # Check if the file exists; if not, create it and write the header
    file_exists = os.path.isfile(filename)

    with open(filename, mode='a', newline='') as file:
        writer = csv.writer(file)
        
        # Write header if file is new
        if not file_exists:
            writer.writerow(["Temperature Value"])
        
        # Write the random temperature value
        writer.writerow([temperature_value])
    
    # Update the label with the latest temperature value
    moisture_label.configure(text=f"Latest Temperature Value: {temperature_value:.2f}°C")

    # Schedule the next testing after 10 seconds (10000 milliseconds)
    root.after(10000, test_temperature)

def start_stop_daylight_testing():
    global daylight_active
    clear_display()  # Clear the display when starting or stopping testing
    if daylight_active:
        stop_daylight_testing()
    else:
        start_daylight_testing()

def start_daylight_testing():
    global daylight_active
    daylight_active = True
    start_stop_daylight_button.configure(text="Stop Daylight Testing")  # Change button text
    test_daylight()

def stop_daylight_testing():
    global daylight_active
    daylight_active = False
    start_stop_daylight_button.configure(text="Start Daylight Testing")  # Reset button text
    clear_display()  # Clear the displayed values when stopping

def test_daylight():
    global daylight_active

    if not daylight_active:
        return  # Stop testing if not active

    # Generate a random daylight value between realistic levels (0 to 12 hours)
    daylight_value = random.uniform(0, 12)  # Daylight hours

    # Define the CSV file name for daylight
    filename = "daylight_data.csv"

    # Check if the file exists; if not, create it and write the header
    file_exists = os.path.isfile(filename)

    with open(filename, mode='a', newline='') as file:
        writer = csv.writer(file)
        
        # Write header if file is new
        if not file_exists:
            writer.writerow(["Daylight Hours"])
        
        # Write the random daylight value
        writer.writerow([daylight_value])
    
    # Update the label with the latest daylight value
    moisture_label.configure(text=f"Latest Daylight Value: {daylight_value:.2f} hours")

    # Schedule the next testing after 10 seconds (10000 milliseconds)
    root.after(10000, test_daylight)

def start_stop_ph_testing():
    global ph_active
    clear_display()  # Clear the display when starting or stopping testing
    if ph_active:
        stop_ph_testing()
    else:
        start_ph_testing()

def start_ph_testing():
    global ph_active
    ph_active = True
    start_stop_ph_button.configure(text="Stop pH Testing")  # Change button text
    test_ph()

def stop_ph_testing():
    global ph_active
    ph_active = False
    start_stop_ph_button.configure(text="Start pH Testing")  # Reset button text
    clear_display()  # Clear the displayed values when stopping

def test_ph():
    global ph_active

    if not ph_active:
        return  # Stop testing if not active

    # Generate a random pH value between realistic levels (typically 4 to 8 for soil)
    ph_value = random.uniform(4.0, 8.0)  # Typical pH range for soil

    # Define the CSV file name for pH
    filename = "soil_ph_data.csv"

    # Check if the file exists; if not, create it and write the header
    file_exists = os.path.isfile(filename)

    with open(filename, mode='a', newline='') as file:
        writer = csv.writer(file)
        
        # Write header if file is new
        if not file_exists:
            writer.writerow(["pH Value"])
        
        # Write the random pH value
        writer.writerow([ph_value])
    
    # Update the label with the latest pH value
    moisture_label.configure(text=f"Latest pH Value: {ph_value:.2f}")

    # Schedule the next testing after 10 seconds (10000 milliseconds)
    root.after(10000, test_ph)

def read_data_and_suggest():
    clear_display()  # Clear the display before reading data
    filename_moisture = "soil_moisture_data.csv"
    filename_temperature = "temperature_data.csv"
    filename_daylight = "daylight_data.csv"
    filename_ph = "soil_ph_data.csv"
    
    moisture_info = ""
    temperature_info = ""
    daylight_info = ""
    ph_info = ""

    # Read and process soil moisture data
    if os.path.isfile(filename_moisture):
        total_moisture = 0
        count_moisture = 0

        with open(filename_moisture, mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            for row in reader:
                if row:
                    total_moisture += float(row[0])
                    count_moisture += 1

        if count_moisture > 0:
            average_moisture = total_moisture / count_moisture
            moisture_info = f"Average Moisture: {average_moisture:.2f}%\nSuggestion: {provide_suggestion(average_moisture)}"
        else:
            moisture_info = "No moisture data found."

    # Read and process temperature data
    if os.path.isfile(filename_temperature):
        total_temperature = 0
        count_temperature = 0

        with open(filename_temperature, mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            for row in reader:
                if row:
                    total_temperature += float(row[0])
                    count_temperature += 1

        if count_temperature > 0:
            average_temperature = total_temperature / count_temperature
            temperature_info = f"Average Temperature: {average_temperature:.2f}°C\nSuggestion: {provide_temperature_suggestion(average_temperature)}"
        else:
            temperature_info = "No temperature data found."

    # Read and process daylight data
    if os.path.isfile(filename_daylight):
        total_daylight = 0
        count_daylight = 0

        with open(filename_daylight, mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            for row in reader:
                if row:
                    total_daylight += float(row[0])
                    count_daylight += 1

        if count_daylight > 0:
            average_daylight = total_daylight / count_daylight
            daylight_info = f"Average Daylight: {average_daylight:.2f} hours\nSuggestion: {provide_daylight_suggestion(average_daylight)}"
        else:
            daylight_info = "No daylight data found."

    # Read and process pH data
    if os.path.isfile(filename_ph):
        total_ph = 0
        count_ph = 0

        with open(filename_ph, mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            for row in reader:
                if row:
                    total_ph += float(row[0])
                    count_ph += 1

        if count_ph > 0:
            average_ph = total_ph / count_ph
            ph_info = f"Average pH: {average_ph:.2f}\nSuggestion: {provide_ph_suggestion(average_ph)}"
        else:
            ph_info = "No pH data found."

    # Display all information
    suggestion_label.configure(text=moisture_info + "\n\n" + temperature_info + "\n\n" + daylight_info + "\n\n" + ph_info)

def provide_suggestion(average):
    if average < 20:
        return "Soil is too dry. Consider watering."
    elif 20 <= average <= 40:
        return "Soil moisture is adequate."
    else:
        return "Soil is too wet. Avoid overwatering."

def provide_temperature_suggestion(average):
    if average < 15:
        return "Temperature is too low. Consider heating." ,
    elif 15 <= average <= 25:
        return "Temperature is comfortable.",
    else:
        return "Temperature is too high. Consider cooling." ,

def provide_daylight_suggestion(average):
    if average < 6:
        return "Insufficient daylight. Consider relocating or supplementing light."
    elif 6 <= average <= 10:
        return "Adequate daylight for most plants."
    else:
        return "Excessive daylight. Consider providing shade."

def provide_ph_suggestion(average):
    if average < 6.0:
        return "Soil is too acidic. Consider adding lime."
    elif 6.0 <= average <= 7.0:
        return "Soil pH is optimal."
    else:
        return "Soil is too alkaline. Consider adding sulfur."


# Center the login frame
frame = customtkinter.CTkFrame(master=root)
frame.pack(pady=100, padx=100, fill="both", expand=True)

label = customtkinter.CTkLabel(master=frame, text="Login System")
label.pack(pady=12, padx=10)

entry1 = customtkinter.CTkEntry(master=frame, placeholder_text="Username")
entry1.pack(pady=12, padx=10)
entry2 = customtkinter.CTkEntry(master=frame, placeholder_text="Password", show="*")
entry2.pack(pady=12, padx=10)

button = customtkinter.CTkButton(master=frame, text="Login", command=login)
button.pack(pady=12, padx=10)
checkbox = customtkinter.CTkCheckBox(master=frame, text="Remember Me")
checkbox.pack(pady=12, padx=10)

root.mainloop()
