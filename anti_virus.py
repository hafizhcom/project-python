import tkinter as tk
from tkinter import ttk, messagebox
import random
import time
import threading
import os
from datetime import datetime

class GrokShield:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("GROK SHIELD - ANTI VIRUS LEGENDARY")
        self.root.geometry("900x620")
        self.root.configure(bg="#0a0a0a")
        self.root.resizable(False, False)

        self.threats_found = 0
        self.is_scanning = False

        self.setup_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def setup_ui(self):
        # Header
        tk.Label(self.root, text="GROK SHIELD",
                 font=("Courier", 34, "bold"),
                 fg="#00ffaa", bg="#0a0a0a").pack(pady=15)

        tk.Label(self.root, text="REAL-TIME THREAT ELIMINATOR v2.0",
                 font=("Courier", 12),
                 fg="#ff4444", bg="#0a0a0a").pack()

        # Status
        frame = tk.Frame(self.root, bg="#111111", bd=3, relief="ridge")
        frame.pack(pady=15, padx=40, fill="x")

        self.status_label = tk.Label(frame, text="● SYSTEM SECURE",
                                     font=("Courier", 16, "bold"),
                                     fg="#00ff00", bg="#111111")
        self.status_label.pack(pady=10)

        self.time_label = tk.Label(frame, text="", fg="#888", bg="#111111")
        self.time_label.pack()

        # Progress
        self.progress = ttk.Progressbar(self.root, length=700)
        self.progress.pack(pady=15)

        self.scan_label = tk.Label(self.root, text="Ready to scan...",
                                   fg="#aaa", bg="#0a0a0a")
        self.scan_label.pack()

        # Buttons
        btn_frame = tk.Frame(self.root, bg="#0a0a0a")
        btn_frame.pack(pady=25)

        tk.Button(btn_frame, text="🚀 QUICK SCAN", width=18, height=2,
                  bg="#00aa66", fg="white",
                  command=self.quick_scan).grid(row=0, column=0, padx=10)

        tk.Button(btn_frame, text="☢️ FULL SCAN", width=18, height=2,
                  bg="#aa0000", fg="white",
                  command=self.full_scan).grid(row=0, column=1, padx=10)

        self.kill_btn = tk.Button(btn_frame, text="🗡️ KILL VIRUS",
                                 width=18, height=2,
                                 bg="#ff0000", fg="white",
                                 state="disabled",
                                 command=self.kill_virus)
        self.kill_btn.grid(row=0, column=2, padx=10)

        # Log
        log_frame = tk.LabelFrame(self.root, text=" THREAT LOG ",
                                  fg="white", bg="#0a0a0a")
        log_frame.pack(pady=10, padx=40, fill="both", expand=True)

        self.log_text = tk.Text(log_frame, bg="#000", fg="#00ffcc",
                                font=("Courier", 10))
        self.log_text.pack(fill="both", expand=True)

        self.update_time()

    def update_time(self):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.time_label.config(text=now)
        self.root.after(1000, self.update_time)

    def log(self, msg):
        self.log_text.insert(tk.END, f"[{datetime.now().strftime('%H:%M:%S')}] {msg}\n")
        self.log_text.see(tk.END)

    def quick_scan(self):
        if not self.is_scanning:
            threading.Thread(target=self.scan, args=(20,)).start()

    def full_scan(self):
        if not self.is_scanning:
            threading.Thread(target=self.scan, args=(50,)).start()

    def scan(self, speed):
        self.is_scanning = True
        self.progress["value"] = 0
        self.threats_found = 0

        self.status_label.config(text="● SCANNING...", fg="#ffaa00")
        self.scan_label.config(text="Scanning files...")

        for i in range(100):
            time.sleep(speed / 100)
            self.progress["value"] = i + 1
            self.root.update_idletasks()

            # Simulasi scan file asli
            fake_file = f"C:/System/file_{random.randint(100,999)}.dll"
            self.log(f"Scanning: {fake_file}")

            # Random virus
            if random.randint(1, 100) > 94:
                self.threats_found += 1
                self.log(f"⚠ Virus found: trojan_{random.randint(1000,9999)}.exe")

        if self.threats_found > 0:
            self.status_label.config(text="● SYSTEM INFECTED", fg="#ff0000")
            self.scan_label.config(text=f"{self.threats_found} threats found!")
            self.kill_btn.config(state="normal")
        else:
            self.status_label.config(text="● SYSTEM SECURE", fg="#00ff00")
            self.scan_label.config(text="No threats found")

        self.log("Scan finished.")
        self.is_scanning = False

    def kill_virus(self):
        self.log("🗡 Removing threats...")
        time.sleep(1)

        self.threats_found = 0
        self.kill_btn.config(state="disabled")
        self.status_label.config(text="● SYSTEM SECURE", fg="#00ff00")
        self.scan_label.config(text="System clean!")

        self.log("✅ All threats removed.")

    def on_close(self):
        if self.is_scanning:
            messagebox.showwarning("Warning", "Scan still running!")
        else:
            self.root.destroy()


if __name__ == "__main__":
    app = GrokShield()
    app.root.mainloop()