import tkinter as tk
from tkinter import messagebox
import random
import csv

class SensorGUI:
    def __init__(self, master):
        self.master = master
        master.title("Sensor Testing GUI")
        master.configure(bg="#333")

        self.frame = tk.Frame(master, pady=20, padx=20, bg="#333")
        self.frame.pack(expand=True, fill='both')

        self.moisture_label = tk.Label(self.frame, text="Moisture Level: N/A", font=("Arial", 16), bg="#333", fg="white")
        self.moisture_label.grid(row=0, column=0, padx=10, pady=5, sticky='w')

        self.temperature_label = tk.Label(self.frame, text="Soil Temperature: N/A", font=("Arial", 16), bg="#333", fg="white")
        self.temperature_label.grid(row=1, column=0, padx=10, pady=5, sticky='w')

        self.ph_label = tk.Label(self.frame, text="Soil pH: N/A", font=("Arial", 16), bg="#333", fg="white")
        self.ph_label.grid(row=2, column=0, padx=10, pady=5, sticky='w')

        self.light_label = tk.Label(self.frame, text="Soil Light Level: N/A", font=("Arial", 16), bg="#333", fg="white")
        self.light_label.grid(row=3, column=0, padx=10, pady=5, sticky='w')

        self.moisture_button = tk.Button(self.frame, text="Start Moisture Testing", command=self.toggle_moisture_test, font=("Arial", 16, "bold"), bg="#4CAF50", fg="white", bd=0)
        self.moisture_button.grid(row=0, column=1, padx=10, pady=5, sticky='ew')

        self.temperature_button = tk.Button(self.frame, text="Start Temperature Testing", command=self.start_temperature_test, font=("Arial", 16, "bold"), bg="#2196F3", fg="white", bd=0)
        self.temperature_button.grid(row=1, column=1, padx=10, pady=5, sticky='ew')

        self.ph_button = tk.Button(self.frame, text="Start Soil PH Testing", command=self.test_ph, font=("Arial", 16, "bold"), bg="#FFC107", fg="white", bd=0)
        self.ph_button.grid(row=2, column=1, padx=10, pady=5, sticky='ew')

        self.light_button = tk.Button(self.frame, text="Start Light Level Testing", command=self.test_light, font=("Arial", 16, "bold"), bg="#9C27B0", fg="white", bd=0)
        self.light_button.grid(row=3, column=1, padx=10, pady=5, sticky='ew')

        self.launch_button = tk.Button(self.frame, text="Launch Drones", command=self.launch_drones_prompt, font=("Arial", 16, "bold"), bg="#FF5722", fg="white", bd=0)
        self.launch_button.grid(row=4, column=1, padx=10, pady=5, sticky='ew')

        # Configure the grid to expand
        self.frame.columnconfigure(0, weight=1)
        self.frame.columnconfigure(1, weight=1)

        self.moisture_testing = False
        self.moisture_data = []

        self.temperature_testing = False
        self.temperature_data = []

        self.ph_testing = False
        self.ph_data = []

        self.light_testing = False
        self.light_data = []

        self.temperature_data_file = 'temperature_data.csv'

        # Bind full screen event
        self.master.bind("<F11>", self.toggle_fullscreen)
        self.master.bind("<Escape>", self.exit_fullscreen)
        self.fullscreen = False

    def toggle_fullscreen(self, event=None):
        self.fullscreen = not self.fullscreen
        self.master.attributes("-fullscreen", self.fullscreen)
        return "break"

    def exit_fullscreen(self, event=None):
        self.fullscreen = False
        self.master.attributes("-fullscreen", False)
        return "break"

    def toggle_moisture_test(self):
        if self.moisture_testing:
            self.moisture_testing = False
            self.moisture_button.config(text="Start Moisture Testing")
            self.show_stop_message("Moisture")
        else:
            self.moisture_testing = True
            self.moisture_button.config(text="Stop Moisture Testing")
            self.update_moisture()

    def update_moisture(self):
        if self.moisture_testing:
            moisture_level = random.randint(55, 100)
            self.moisture_label.config(text=f"Moisture Level: {moisture_level}%")
            self.moisture_data.append(moisture_level)
            if moisture_level < 60:
                messagebox.showwarning("Moisture Alert", "Moisture level is too low! Launch Drones!!!")
            self.write_to_csv(self.moisture_data, 'moisture_data.csv')
            self.master.after(5000, self.update_moisture)

    def start_temperature_test(self):
        if not self.temperature_testing:
            self.temperature_testing = True
            self.temperature_button.config(text="Stop Temperature Testing")
            self.update_temperature()
        else:
            self.temperature_testing = False
            self.temperature_button.config(text="Start Temperature Testing")
            self.save_temperature_data()
            self.show_stop_message("Temperature")

    def update_temperature(self):
        if self.temperature_testing:
            temperature = random.uniform(0, 40)
            self.temperature_label.config(text=f"Soil Temperature: {temperature:.2f}°C")
            self.temperature_data.append(temperature)
            if 5 <= temperature < 10:
                messagebox.showinfo("Temperature Alert", "Soil temperature level is fair.")
            elif 10 <= temperature < 15:
                messagebox.showinfo("Temperature Alert", "Soil temperature level is good.")
            elif 15 <= temperature < 18:
                messagebox.showinfo("Temperature Alert", "Soil temperature level is great.")
            elif 18 <= temperature < 35:
                messagebox.showinfo("Temperature Alert", "Soil temperature level is best.")
            elif temperature < 5 or temperature >= 35:
                messagebox.showinfo("Temperature Alert", "Soil temperature level is poor.")
            self.write_to_csv(self.temperature_data, self.temperature_data_file)
            self.master.after(5000, self.update_temperature)

    def test_ph(self):
        if not self.ph_testing:
            self.ph_testing = True
            self.ph_button.config(state=tk.DISABLED)
            self.ph_label.config(text="Testing Soil pH...")
            self.master.after(5000, self.show_ph_result)

    def show_ph_result(self):
        ph_level = random.uniform(4.3, 7.0)
        self.ph_label.config(text=f"Soil pH: {ph_level:.2f}")
        self.ph_data.append(ph_level)
        if 4.5 <= ph_level < 5:
            messagebox.showinfo("pH Alert", "Soil pH level is fair.")
        elif 5 <= ph_level < 6:
            messagebox.showinfo("pH Alert", "Soil pH level is good.")
        elif 6 <= ph_level < 6.5:
            messagebox.showinfo("pH Alert", "Soil pH level is great.")
        elif 6.5 <= ph_level < 7:
            messagebox.showinfo("pH Alert", "Soil pH level is excellent.")
        elif ph_level < 4.5:
            messagebox.showinfo("pH Alert", "Soil pH level is poor. Add more nutrients")
        if random.random() < 0.1:
            messagebox.showinfo("Drone Suggestion", "Soil pH level indicates the need for drone intervention! Launch Drones!!!")
        self.write_to_csv(self.ph_data, 'ph_data.csv')
        self.ph_testing = False
        self.ph_button.config(state=tk.NORMAL)

    def test_light(self):
        if not self.light_testing:
            self.light_testing = True
            light_hours = random.randint(0, 12)
            self.light_label.config(text=f"Soil Light Level: {light_hours:.2f} hrs")
            self.light_data.append(light_hours)
            if 4 <= light_hours < 6:
                messagebox.showinfo("Light Alert", "Soil light level is fair.")
            elif 6 <= light_hours < 8:
                messagebox.showinfo("Light Alert", "Soil light level is great.")
            elif 8 <= light_hours < 10:
                messagebox.showinfo("Light Alert", "Soil light level is excellent.")
            elif light_hours < 4:
                messagebox.showinfo("Light Alert", "Soil light level is poor.")
            elif light_hours >= 10:
                messagebox.showinfo("Light Alert", "Soil light level is best.")
            self.write_to_csv(self.light_data, 'light_data.csv')
            self.show_stop_message("Light")

    def launch_drones(self, task):
        if task == "watering":
            messagebox.showinfo("Drone Task", "Drones launched for watering plants.")
        elif task == "nutrient":
            messagebox.showinfo("Drone Task", "Drones launched for adding nutrients.")
        else:
            messagebox.showerror("Drone Task", "Invalid task specified.")

    def launch_drones_prompt(self):
        task = messagebox.askquestion("Drone Task Selection", "Do you want to perform a task with drones?")
        if task == "yes":
            task_type = messagebox.askquestion("Drone Task Type", "Do you want to Water the Plants")
            if task_type == "yes":
                self.launch_drones("watering")
            elif task_type == "no":
                task_type = messagebox.askquestion("Drone Task Type", "do you want to Add Nutrients")
                if task_type == "yes":
                    self.launch_drones("nutrient")
                else:
                    print("Drones Canceled")

    def show_stop_message(self, sensor_type):
        if sensor_type == "Moisture":
            data = self.moisture_data
            unit = "%"
        elif sensor_type == "Temperature":
            data = self.temperature_data
            unit = "°C"
        elif sensor_type == "pH":
            data = self.ph_data
            unit = ""
        elif sensor_type == "Light":
            data = self.light_data
            unit = "hrs"
        else:
            return

        if data:
            average_value = sum(data) / len(data)
            message = f"{sensor_type} testing has been stopped.\nAverage {sensor_type} Level: {average_value:.2f}{unit}\nCondition: "
            if sensor_type == "Temperature":
                if 5 <= average_value < 10:
                    message += "Fair"
                elif 10 <= average_value < 15:
                    message += "Good"
                elif 15 <= average_value < 18:
                    message += "Great"
                elif 18 <= average_value < 35:
                    message += "Best"
                elif average_value < 5 or average_value >= 35:
                    message += "Poor"
            elif sensor_type == "pH":
                if 4.5 <= average_value < 5:
                    message += "Fair"
                elif 5 <= average_value < 6:
                    message += "Good"
                elif 6 <= average_value < 6.5:
                    message += "Great"
                elif 6.5 <= average_value < 7:
                    message += "Excellent"
                elif average_value < 4.5:
                    message += "Poor"
            elif sensor_type == "Light":
                if 4 <= average_value < 6:
                    message += "Fair"
                elif 6 <= average_value < 8:
                    message += "Great"
                elif 8 <= average_value < 10:
                    message += "Excellent"
                elif average_value < 4:
                    message += "Poor"
                elif average_value >= 10:
                    message += "Best"
            messagebox.showinfo(f"{sensor_type} Testing Stopped", message)
        else:
            messagebox.showinfo(f"{sensor_type} Testing Stopped", f"{sensor_type} testing has been stopped.\nNo data collected.")

    def save_temperature_data(self):
        with open(self.temperature_data_file, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["Temperature (°C)"])
            for temperature in self.temperature_data:
                writer.writerow([temperature])

    def write_to_csv(self, data, filename):
        with open(filename, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([filename])
            for value in data:
                writer.writerow([value])

def main():
    root = tk.Tk()
    root.geometry("800x600")
    app = SensorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
