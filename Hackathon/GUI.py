import tkinter as tk
import random
import csv

class SensorGUI:
    def __init__(self, master):
        self.master = master
        master.title("Sensor Testing GUI")
        master.configure(bg="#333")

        self.frame = tk.Frame(master, pady=20, bg="#333")
        self.frame.pack()

        self.moisture_label = tk.Label(self.frame, text="Moisture Level: N/A", font=("Arial", 12), bg="#333", fg="white")
        self.moisture_label.grid(row=0, column=0, padx=10)

        self.moisture_button = tk.Button(self.frame, text="Start Moisture Testing", command=self.toggle_moisture_test, width=20, font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", bd=0)
        self.moisture_button.grid(row=1, column=0, padx=10)

        self.temperature_button = tk.Button(self.frame, text="Start Temperature Testing", command=self.start_temperature_test, width=20, font=("Arial", 12, "bold"), bg="#2196F3", fg="white", bd=0)
        self.temperature_button.grid(row=1, column=1, padx=10)

        self.launch_button = tk.Button(self.frame, text="Launch Drones", command=self.launch_drones, width=20, font=("Arial", 12, "bold"), bg="#FF5722", fg="white", bd=0)
        self.launch_button.grid(row=1, column=2, padx=10)

        self.moisture_testing = False

        self.moisture_data_file = 'moisture_data.csv'
        self.moisture_data_writer = None

    def toggle_moisture_test(self):
        if self.moisture_testing:
            self.moisture_testing = False
            self.moisture_button.config(text="Start Moisture Testing")
        else:
            self.moisture_testing = True
            self.moisture_button.config(text="Stop Moisture Testing")
            self.update_moisture()

    def update_moisture(self):
        if self.moisture_testing:
            moisture_level = random.randint(0, 100)
            self.moisture_label.config(text=f"Moisture Level: {moisture_level}%")
            self.save_moisture_data(moisture_level)
            self.master.after(1000, self.update_moisture)  # Update every 1 second

    def save_moisture_data(self, moisture_level):
        with open(self.moisture_data_file, 'a', newline='') as csvfile:
            if self.moisture_data_writer is None:
                self.moisture_data_writer = csv.writer(csvfile)
                self.moisture_data_writer.writerow(['Moisture Level'])
            self.moisture_data_writer.writerow([moisture_level])

    def start_temperature_test(self):
        print("Starting Temperature Testing...")
        # Code to start temperature testing goes here

    def launch_drones(self):
        print("Launching Drones...")
        # Code to launch drones goes here

def main():
    root = tk.Tk()
    app = SensorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
