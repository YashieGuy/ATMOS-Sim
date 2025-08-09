import pandas as pd 
import random
import time
import tkinter as tk
from tkinter import ttk
from math import sin, pi, cos

# Load and clean data
engine_data = pd.read_csv("icao_emissions - Sheet1.csv")
engine_data.columns = engine_data.columns.str.strip()

# Simulate engine data
def generate_jet_engine_data(engine_number):
    row = engine_data.sample().iloc[0]

    n1 = round(row["N1 (%)"], 2)
    n2 = round(row["N2 (%)"], 2)
    fuel_flow = round(row["Fuel Flow (kg/s)"] * 3600, 1)
    oil_pressure = round(row["Oil Pressure (psi)"], 1)
    vibration = round(row["Vibration (in/s)"], 2)

    status = []
    surge_risk = False
    dissipation_loss = False
    entropy_rise = False

    if abs(n1 - n2) > 25:
        surge_risk = True
        status.append("SurgeRisk: Compressor surge — Detected")

    if n2 > 95:
        dissipation_loss = True
        status.append("EfficiencyLoss: Tip leakage — Likely")

    if fuel_flow > 3000:
        entropy_rise = True
        status.append("EntropyRise: High fuel burn — Investigate")

    return {
        f"engine_{engine_number}_N1_%": n1,
        f"engine_{engine_number}_N2_%": n2,
        f"engine_{engine_number}_FuelFlow_kg_hr": fuel_flow,
        f"engine_{engine_number}_OilPressure_psi": oil_pressure,
        f"engine_{engine_number}_Vibration_in_sec": vibration,
        f"engine_{engine_number}_SurgeRisk": surge_risk,
        f"engine_{engine_number}_EfficiencyLoss": dissipation_loss,
        f"engine_{engine_number}_EntropyRise": entropy_rise,
        f"engine_{engine_number}_StatusFlags": status
    }

def generate_aircraft_jet_data():
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    data = {"timestamp": timestamp}
    for engine in [1, 2]:
        data.update(generate_jet_engine_data(engine))
    return data

# GUI class
class JetEngineGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Jet Engine AI Diagnostic Interface")
        self.root.geometry("1200x800")
        self.root.resizable(True, True)
        self.labels = {}
        self.value_labels = {}
        self.canvas_angle = 0
        print("Building GUI components...")
        self.build_gui()
        print("Starting data updates...")
        self.update_gui()
        print("Starting animation...")
        self.animate_diagram()
        print("GUI initialization complete.")

    def build_gui(self):
        title = ttk.Label(self.root, text="Jet Engine Live Monitoring Dashboard", font=("Helvetica", 20, "bold"), foreground="white", background="#002b36")
        title.pack(fill="x", pady=10)

        self.timestamp_label = ttk.Label(self.root, text="", font=("Courier", 12), background="#073642", foreground="white")
        self.timestamp_label.pack(fill="x")

        self.canvas = tk.Canvas(self.root, width=880, height=200, bg="#073642", highlightthickness=0)
        self.canvas.pack(pady=10)

        self.readout_frame = tk.Frame(self.root, bg="white", width=850, height=360)
        self.readout_frame.pack(pady=10)
        self.readout_frame.pack_propagate(False)

        for engine in [1, 2]:
            tk.Label(self.readout_frame, text=f"ENGINE {engine}", font=("Helvetica", 14, "bold"), bg="white").grid(row=engine*20, column=0, sticky="w", pady=5, columnspan=2)
            for i, key in enumerate([
                "N1_%", "N2_%", "FuelFlow_kg_hr",
                "OilPressure_psi", "Vibration_in_sec",
                "SurgeRisk", "EfficiencyLoss", "EntropyRise", "StatusFlags"]):

                full_key = f"engine_{engine}_{key}"

                label = tk.Label(self.readout_frame, text=f"{full_key}:", font=("Courier", 10, "bold"),
                                bg="white", anchor="w", width=30)
                label.grid(row=engine*20 + i + 1, column=0, sticky="nw")

                if key == "StatusFlags":
                    value_label = tk.Label(self.readout_frame, text="", font=("Courier", 10),
                                        bg="white", fg="#004080", anchor="nw", justify="left",
                                        wraplength=600, width=78, height=4)
                else:
                    value_label = tk.Label(self.readout_frame, text="", font=("Courier", 10),
                                        bg="white", fg="#004080", anchor="w", width=78)

                value_label.grid(row=engine*20 + i + 1, column=1, sticky="w")
                self.labels[full_key] = label
                self.value_labels[full_key] = value_label

    def update_gui(self):
        data = generate_aircraft_jet_data()
        self.timestamp_label.config(text=f"Timestamp: {data['timestamp']}")

        for key, value_label in self.value_labels.items():
            value = data.get(key, "")
            if isinstance(value, list):
                value = "; ".join(value)

            
            color = "#004080"

            
            if any(flag in key for flag in ["SurgeRisk", "EfficiencyLoss", "EntropyRise"]) and value:
                color = "red"

            value_label.config(text=f"{value}", fg=color)


        self.root.after(1000, self.update_gui)

    def animate_diagram(self):
        self.canvas.delete("all")

        W, H = 880, 200
        center_x, center_y = W // 2, H // 2
        radius = 60
        blade_count = 12

        for i in range(blade_count):
            angle = (2 * pi / blade_count) * i + self.canvas_angle
            X = center_x + radius * sin(angle)
            Y = center_y + radius * cos(angle)
            self.canvas.create_line(center_x, center_y, X, Y, fill="#00ffcc", width=3)

        self.canvas.create_oval(center_x - radius, center_y - radius,
                                center_x + radius, center_y + radius,
                                outline="#268bd2", width=3)

        self.canvas.create_text(center_x, center_y + 80, text="Spinning Turbofan Simulation",
                                font=("Helvetica", 12), fill="white")

        self.canvas_angle += 0.2
        self.root.after(50, self.animate_diagram)

# Main launcher
def main():
    try:
        import os
        os.environ['DISPLAY'] = ':0'
        
        root = tk.Tk()
        root.title("Jet Engine AI Diagnostic Interface")
        root.configure(bg="#002b36")
        root.geometry("1200x800")
        root.attributes('-topmost', True)  
        root.update()  
        
        print("Creating GUI components...")
        gui = JetEngineGUI(root)
        print("GUI created successfully, starting mainloop...")
        
        
        root.lift()
        root.focus_force()
        root.mainloop()
        
    except Exception as e:
        print(f"Error starting GUI: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("Starting jet engine simulation...")
    main()
