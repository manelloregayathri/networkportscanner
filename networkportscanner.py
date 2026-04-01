import socket
import threading
import tkinter as tk
from tkinter import messagebox, scrolledtext

# -------------------------
# PORT SCAN FUNCTION
# -------------------------
def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        sock.close()

        if result == 0:
            result_box.insert(tk.END, f"✅ Port {port} is OPEN\n")

    except:
        pass

# -------------------------
# START SCAN
# -------------------------
def start_scan():
    target = entry_target.get().strip()
    start_port = entry_start.get().strip()
    end_port = entry_end.get().strip()

    # Validation
    if not target or not start_port or not end_port:
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        start_port = int(start_port)
        end_port = int(end_port)
    except:
        messagebox.showerror("Error", "Ports must be numbers")
        return

    if start_port > end_port:
        messagebox.showerror("Error", "Start port must be less than end port")
        return

    result_box.delete(1.0, tk.END)
    result_box.insert(tk.END, f"🔍 Scanning {target}...\n\n")

    # Multithreading for speed
    for port in range(start_port, end_port + 1):
        thread = threading.Thread(target=scan_port, args=(target, port))
        thread.daemon = True
        thread.start()

# -------------------------
# CLEAR OUTPUT
# -------------------------
def clear_output():
    result_box.delete(1.0, tk.END)

# -------------------------
# GUI DESIGN
# -------------------------
root = tk.Tk()
root.title("Network Port Scanner")
root.geometry("600x450")
root.resizable(False, False)

# Title
tk.Label(root, text="🔍 Network Port Scanner", font=("Arial", 16, "bold")).pack(pady=10)

# Target input
tk.Label(root, text="Target IP / Domain").pack()
entry_target = tk.Entry(root, width=40)
entry_target.pack(pady=5)

# Port range frame
frame_ports = tk.Frame(root)
frame_ports.pack(pady=5)

tk.Label(frame_ports, text="Start Port").grid(row=0, column=0, padx=5)
entry_start = tk.Entry(frame_ports, width=10)
entry_start.grid(row=0, column=1, padx=5)

tk.Label(frame_ports, text="End Port").grid(row=0, column=2, padx=5)
entry_end = tk.Entry(frame_ports, width=10)
entry_end.grid(row=0, column=3, padx=5)

# Buttons
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

tk.Button(frame_buttons, text="Start Scan", command=start_scan, bg="green", fg="white", width=15).grid(row=0, column=0, padx=10)
tk.Button(frame_buttons, text="Clear", command=clear_output, bg="red", fg="white", width=10).grid(row=0, column=1, padx=10)

# Output box
result_box = scrolledtext.ScrolledText(root, width=70, height=18)
result_box.pack(pady=10)

# Run app
root.mainloop()