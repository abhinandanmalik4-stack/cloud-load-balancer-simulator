# resource_manager_full.py
import tkinter as tk
from tkinter import ttk, simpledialog, messagebox

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Resource Manager")
        self.configure(bg="#f2f2f7")
        # Data
        self.servers = [{"name":"Server 1","cap":100,"load":0},
                        {"name":"Server 2","cap":80,"load":0}]
        self.tasks   = [{"name":"Task A","load":30,"assigned":None},
                        {"name":"Task B","load":20,"assigned":None}]
        # UI state
        self.server_bars = []   # list of (frame,label,progress)
        self._build_ui()
        self.refresh_all()

    def _build_ui(self):
        main = tk.Frame(self, bg="#f2f2f7")
        main.pack(fill="both", expand=True, padx=12, pady=12)

        left  = tk.Frame(main, bg="#f2f2f7")
        mid   = tk.Frame(main, bg="#f2f2f7")
        right = tk.Frame(main, bg="#f2f2f7")
        left.grid(row=0, column=0, sticky="ns", padx=8)
        mid.grid(row=0, column=1, sticky="ns", padx=8)
        right.grid(row=0, column=2, sticky="nsew", padx=8)
        main.columnconfigure(2, weight=1)

        # Button color (may be ignored by some themes, Windows usually honors it)
        btn_cfg = {"bg": "#0078ff", "fg": "white", "activebackground": "#005fcc", "relief": "raised", "bd": 1, "font": ("Segoe UI", 10)}

        # --- Servers column ---
        tk.Label(left, text="Servers", font=("Segoe UI", 12, "bold"), bg="#f2f2f7").pack(anchor="w")
        self.serv_list = tk.Listbox(left, width=28, height=10, font=("Segoe UI", 10))
        self.serv_list.pack(fill="x", pady=6)
        tk.Button(left, text="Add Server", command=self.add_server, **btn_cfg).pack(fill="x", pady=3)
        tk.Button(left, text="Remove Server", command=self.remove_server, **btn_cfg).pack(fill="x", pady=3)
        tk.Button(left, text="Reset Loads", command=self.reset_loads, **btn_cfg).pack(fill="x", pady=3)

        # --- Tasks column ---
        tk.Label(mid, text="Tasks", font=("Segoe UI", 12, "bold"), bg="#f2f2f7").pack(anchor="w")
        self.task_list = tk.Listbox(mid, width=28, height=10, font=("Segoe UI", 10))
        self.task_list.pack(fill="x", pady=6)
        tk.Button(mid, text="Add Task", command=self.add_task, **btn_cfg).pack(fill="x", pady=3)
        tk.Button(mid, text="Remove Task", command=self.remove_task, **btn_cfg).pack(fill="x", pady=3)
        tk.Button(mid, text="Assign", command=self.assign_selected, **btn_cfg).pack(fill="x", pady=3)
        tk.Button(mid, text="Unassign", command=self.unassign_selected, **btn_cfg).pack(fill="x", pady=3)
        tk.Button(mid, text="Assign All", command=self.assign_all, **btn_cfg).pack(fill="x", pady=3)
        tk.Button(mid, text="Unassign All", command=self.unassign_all, **btn_cfg).pack(fill="x", pady=3)

        # --- Right column (server bars + logs) ---
        tk.Label(right, text="Server Loads", font=("Segoe UI", 12, "bold"), bg="#f2f2f7").pack(anchor="w")
        self.bars_container = tk.Frame(right, bg="#f2f2f7")
        self.bars_container.pack(fill="x", pady=(6,10))

        # control buttons
        tk.Button(right, text="Refresh", command=self.refresh_all, **btn_cfg).pack(fill="x", pady=3)
        tk.Button(right, text="Reset All", command=self.reset_all, **btn_cfg).pack(fill="x", pady=3)
        tk.Button(right, text="Clear Logs", command=self.clear_logs, **btn_cfg).pack(fill="x", pady=3)

        tk.Label(right, text="Logs", font=("Segoe UI", 12, "bold"), bg="#f2f2f7").pack(anchor="w", pady=(8,0))
        self.log = tk.Text(right, height=10, state="disabled", font=("Consolas", 10), bg="#ffffff")
        self.log.pack(fill="both", expand=True, pady=6)

    # ---------- helpers ----------
    def log_msg(self, s):
        self.log.config(state="normal")
        self.log.insert("end", s + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def clear_logs(self):
        self.log.config(state="normal")
        self.log.delete(1.0, "end")
        self.log.config(state="disabled")

    def refresh_servers_ui(self):
        # remove extra bars if servers decreased
        while len(self.server_bars) > len(self.servers):
            frm, lbl, bar = self.server_bars.pop()
            frm.destroy()
        # add missing bars for new servers
        for i in range(len(self.server_bars), len(self.servers)):
            frm = tk.Frame(self.bars_container, bg="#f2f2f7")
            frm.pack(fill="x", pady=2)
            lbl = tk.Label(frm, text="", width=18, anchor="w", bg="#f2f2f7")
            lbl.pack(side="left")
            bar = ttk.Progressbar(frm, length=160, maximum=1.0)
            bar.pack(side="left", padx=8)
            self.server_bars.append((frm, lbl, bar))

        # update listbox and bars content
        self.serv_list.delete(0, "end")
        for i, s in enumerate(self.servers):
            self.serv_list.insert("end", f"{i+1}. {s['name']}  {s['load']}/{s['cap']}")
            frm, lbl, bar = self.server_bars[i]
            lbl.config(text=f"{s['name']} {s['load']}/{s['cap']}")
            bar['value'] = min(1.0, s['load'] / s['cap']) if s['cap'] > 0 else 1.0

    def refresh_tasks_ui(self):
        self.task_list.delete(0, "end")
        for i, t in enumerate(self.tasks):
            assigned = f" -> S{t['assigned']+1}" if t['assigned'] is not None else ""
            self.task_list.insert("end", f"{i+1}. {t['name']} L:{t['load']}{assigned}")

    def refresh_all(self):
        self.refresh_servers_ui()
        self.refresh_tasks_ui()

    # ---------- actions ----------
    def add_server(self):
        name = simpledialog.askstring("Server name", "Name:", initialvalue=f"Server {len(self.servers)+1}")
        if not name:
            return
        cap = simpledialog.askinteger("Capacity", "Capacity:", initialvalue=100, minvalue=1)
        if cap is None:
            return
        self.servers.append({"name": name, "cap": cap, "load": 0})
        self.log_msg(f"Added server {name}")
        self.refresh_all()

    def remove_server(self):
        sel = self.serv_list.curselection()
        if not sel:
            return
        idx = sel[0]
        # unassign tasks assigned to removed server and shift indices
        for t in self.tasks:
            if t['assigned'] == idx:
                t['assigned'] = None
            elif t['assigned'] is not None and t['assigned'] > idx:
                t['assigned'] -= 1
        name = self.servers.pop(idx)['name']
        self.log_msg(f"Removed server {name}")
        self.refresh_all()

    def reset_loads(self):
        for s in self.servers:
            s['load'] = 0
        for t in self.tasks:
            t['assigned'] = None
        self.log_msg("Reset loads")
        self.refresh_all()

    def add_task(self):
        name = simpledialog.askstring("Task name", "Name:", initialvalue=f"Task {len(self.tasks)+1}")
        if not name:
            return
        load = simpledialog.askinteger("Load", "Load:", initialvalue=10, minvalue=0)
        if load is None:
            return
        self.tasks.append({"name": name, "load": load, "assigned": None})
        self.log_msg(f"Added task {name}")
        self.refresh_all()

    def remove_task(self):
        sel = self.task_list.curselection()
        if not sel:
            return
        idx = sel[0]
        t = self.tasks.pop(idx)
        if t['assigned'] is not None:
            sidx = t['assigned']
            self.servers[sidx]['load'] = max(0, self.servers[sidx]['load'] - t['load'])
        self.log_msg(f"Removed task {t['name']}")
        self.refresh_all()

    def assign_one(self, t):
        best = None
        bestL = 10**9
        for i, s in enumerate(self.servers):
            if s['load'] + t['load'] <= s['cap'] and s['load'] < bestL:
                best, bestL = i, s['load']
        if best is None:
            self.log_msg(f"Failed to assign {t['name']}")
            return False
        self.servers[best]['load'] += t['load']
        t['assigned'] = best
        self.log_msg(f"Assigned {t['name']}({t['load']}) to {self.servers[best]['name']}")
        return True

    def assign_selected(self):
        sel = self.task_list.curselection()
        if not sel:
            return
        t = self.tasks[sel[0]]
        if t['assigned'] is not None:
            self.log_msg(f"{t['name']} already assigned")
            return
        self.assign_one(t)
        self.refresh_all()

    def assign_all(self):
        for t in self.tasks:
            if t['assigned'] is None:
                self.assign_one(t)
        self.refresh_all()

    def unassign_selected(self):
        sel = self.task_list.curselection()
        if not sel:
            return
        t = self.tasks[sel[0]]
        if t['assigned'] is None:
            self.log_msg("Not assigned")
            return
        s = t['assigned']
        self.servers[s]['load'] = max(0, self.servers[s]['load'] - t['load'])
        t['assigned'] = None
        self.log_msg(f"Unassigned {t['name']}")
        self.refresh_all()

    def unassign_all(self):
        for t in self.tasks:
            if t['assigned'] is not None:
                s = t['assigned']
                self.servers[s]['load'] = max(0, self.servers[s]['load'] - t['load'])
                t['assigned'] = None
        self.log_msg("Unassigned all")
        self.refresh_all()

    def reset_all(self):
        if messagebox.askyesno("Confirm", "Reset all loads and unassign tasks?"):
            self.reset_loads()
            self.log_msg("Reset all")

if __name__ == "__main__":
    App().mainloop()
