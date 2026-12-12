
import tkinter as tk
from tkinter import ttk, messagebox
import time

from core.route_sorter import heap_sort, merge_sort
from core.destination_search import (
    brute_force_search,
    rabin_karp_search
)


class MetroRouteDashboard:

    def __init__(self, root, graph, locations):
        self.root = root
        self.graph = graph
        self.locations = locations

        self.root.title("MetroRoute Explorer")
        self.root.geometry("1050x700")
        self.root.minsize(850, 600)
        self.root.configure(bg="#eef2f7")

        self.create_header()
        self.create_tabs()

    # ---------------- HEADER ----------------

    def create_header(self):
        header = tk.Frame(
            self.root,
            bg="#17365d",
            height=90
        )
        header.pack(fill="x")

        tk.Label(
            header,
            text="METRO ROUTE EXPLORER",
            font=("Arial", 23, "bold"),
            fg="white",
            bg="#17365d"
        ).pack(pady=8)

        tk.Label(
            header,
            text="Smart City Navigation using Graph Algorithms",
            font=("Arial", 11),
            fg="#dce6f1",
            bg="#17365d"
        ).pack()

    # ---------------- TABS ----------------

    def create_tabs(self):
        notebook = ttk.Notebook(self.root)
        notebook.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        self.route_tab = ttk.Frame(notebook)
        self.search_tab = ttk.Frame(notebook)
        self.sort_tab = ttk.Frame(notebook)
        self.map_tab = ttk.Frame(notebook)

        notebook.add(self.route_tab, text="Route Finder")
        notebook.add(self.search_tab, text="Destination Search")
        notebook.add(self.sort_tab, text="Route Sorting")
        notebook.add(self.map_tab, text="City Network")

        self.create_route_tab()
        self.create_search_tab()
        self.create_sort_tab()
        self.create_map_tab()

    # ---------------- ROUTE FINDER ----------------

    def create_route_tab(self):
        tk.Label(
            self.route_tab,
            text="Find the Best Route",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        form = ttk.Frame(self.route_tab)
        form.pack(pady=10)

        ttk.Label(
            form,
            text="Starting Location:"
        ).grid(row=0, column=0, padx=10, pady=10)

        self.start_box = ttk.Combobox(
            form,
            values=self.locations,
            state="readonly",
            width=25
        )
        self.start_box.grid(row=0, column=1, padx=10)

        if self.locations:
            self.start_box.current(0)

        ttk.Label(
            form,
            text="Destination:"
        ).grid(row=1, column=0, padx=10, pady=10)

        self.end_box = ttk.Combobox(
            form,
            values=self.locations,
            state="readonly",
            width=25
        )
        self.end_box.grid(row=1, column=1, padx=10)

        if self.locations:
            self.end_box.current(
                min(1, len(self.locations) - 1)
            )

        ttk.Label(
            form,
            text="Optimize By:"
        ).grid(row=2, column=0, padx=10, pady=10)

        self.optimize_box = ttk.Combobox(
            form,
            values=["distance", "time"],
            state="readonly",
            width=25
        )
        self.optimize_box.grid(row=2, column=1, padx=10)
        self.optimize_box.current(0)

        ttk.Button(
            form,
            text="Find Shortest Route",
            command=self.find_route
        ).grid(
            row=3,
            column=0,
            columnspan=2,
            pady=15
        )

        self.route_result = tk.Text(
            self.route_tab,
            height=10,
            width=75,
            font=("Consolas", 11),
            wrap="word"
        )
        self.route_result.pack(pady=15)

    def find_route(self):
        start = self.start_box.get()
        end = self.end_box.get()
        weight = self.optimize_box.get()

        if not start or not end:
            messagebox.showwarning(
                "Missing Location",
                "Please select both locations."
            )
            return

        if start == end:
            messagebox.showwarning(
                "Invalid Route",
                "Start and destination must be different."
            )
            return

        try:
            path, cost = self.graph.shortest_path(
                start,
                end,
                weight
            )

            self.route_result.delete("1.0", tk.END)

            if path is None:
                self.route_result.insert(
                    tk.END,
                    "No connected route found."
                )
                return

            unit = "km" if weight == "distance" else "minutes"

            self.route_result.insert(
                tk.END,
                "BEST ROUTE FOUND\n\n"
                + " -> ".join(path)
                + f"\n\nTotal {weight}: {cost} {unit}"
            )

        except Exception as error:
            messagebox.showerror(
                "Route Error",
                str(error)
            )

    # ---------------- DESTINATION SEARCH ----------------

    def create_search_tab(self):
        tk.Label(
            self.search_tab,
            text="Search City Destinations",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        self.search_entry = ttk.Entry(
            self.search_tab,
            width=35
        )
        self.search_entry.pack(pady=10)

        self.search_method = ttk.Combobox(
            self.search_tab,
            values=["Brute Force", "Rabin-Karp"],
            state="readonly",
            width=25
        )
        self.search_method.pack(pady=10)
        self.search_method.current(0)

        ttk.Button(
            self.search_tab,
            text="Search",
            command=self.search_destination
        ).pack(pady=10)

        self.search_result = tk.Text(
            self.search_tab,
            height=12,
            width=65,
            font=("Consolas", 11)
        )
        self.search_result.pack(pady=15)

    def search_destination(self):
        pattern = self.search_entry.get().strip()

        if not pattern:
            messagebox.showwarning(
                "Empty Search",
                "Enter a destination name or part of a name."
            )
            return

        method = self.search_method.get()

        start_time = time.perf_counter()

        if method == "Brute Force":
            results = brute_force_search(
                self.locations,
                pattern
            )
        else:
            results = rabin_karp_search(
                self.locations,
                pattern
            )

        elapsed = time.perf_counter() - start_time

        self.search_result.delete("1.0", tk.END)

        if results:
            self.search_result.insert(
                tk.END,
                "MATCHING DESTINATIONS\n\n"
                + "\n".join(results)
            )
        else:
            self.search_result.insert(
                tk.END,
                "No matching destinations found."
            )

        self.search_result.insert(
            tk.END,
            f"\n\nSearch time: {elapsed:.8f} seconds"
        )

    # ---------------- ROUTE SORTING ----------------

    def create_sort_tab(self):
        tk.Label(
            self.sort_tab,
            text="Sort Available Roads",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        self.sort_key = ttk.Combobox(
            self.sort_tab,
            values=["distance", "time"],
            state="readonly",
            width=25
        )
        self.sort_key.pack(pady=10)
        self.sort_key.current(0)

        self.sort_method = ttk.Combobox(
            self.sort_tab,
            values=["Heap Sort", "Merge Sort"],
            state="readonly",
            width=25
        )
        self.sort_method.pack(pady=10)
        self.sort_method.current(0)

        ttk.Button(
            self.sort_tab,
            text="Sort Roads",
            command=self.sort_roads
        ).pack(pady=10)

        self.sort_result = tk.Text(
            self.sort_tab,
            height=15,
            width=75,
            font=("Consolas", 10)
        )
        self.sort_result.pack(pady=15)

    def sort_roads(self):
        routes = []

        for source, connections in self.graph.adjacency_list.items():
            for destination, road in connections.items():

                if source < destination:
                    routes.append({
                        "source": source,
                        "destination": destination,
                        "distance": road["distance"],
                        "time": road["time"]
                    })

        if not routes:
            messagebox.showinfo(
                "No Roads",
                "There are no roads available to sort."
            )
            return

        key = self.sort_key.get()

        if self.sort_method.get() == "Heap Sort":
            sorted_routes = heap_sort(routes, key)
        else:
            sorted_routes = merge_sort(routes, key)

        self.sort_result.delete("1.0", tk.END)

        for route in sorted_routes:
            unit = "km" if key == "distance" else "min"

            self.sort_result.insert(
                tk.END,
                f"{route['source']} -> {route['destination']} | "
                f"{route[key]} {unit}\n"
            )

    # ---------------- CITY NETWORK ----------------

    def create_map_tab(self):
        tk.Label(
            self.map_tab,
            text="City Road Network",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        self.map_canvas = tk.Canvas(
            self.map_tab,
            width=850,
            height=450,
            bg="white",
            highlightthickness=1,
            highlightbackground="#cccccc"
        )
        self.map_canvas.pack(
            pady=10,
            padx=10
        )

        self.draw_network()

    def draw_network(self):
        positions = {
            "Pune": (100, 200),
            "Shivajinagar": (250, 100),
            "Kothrud": (400, 70),
            "Swargate": (250, 300),
            "Hadapsar": (430, 350),
            "Hinjawadi": (700, 100),
            "Wakad": (580, 180),
            "Baner": (480, 120),
            "Pimpri": (700, 300),
            "Lonavala": (800, 400)
        }

        # Draw road connections
        for source, connections in self.graph.adjacency_list.items():
            for destination, road in connections.items():

                if source < destination:
                    if source in positions and destination in positions:

                        x1, y1 = positions[source]
                        x2, y2 = positions[destination]

                        self.map_canvas.create_line(
                            x1, y1,
                            x2, y2,
                            fill="#8aa4c8",
                            width=3
                        )

        # Draw city locations
        for name, (x, y) in positions.items():

            if name in self.locations:

                self.map_canvas.create_oval(
                    x - 25,
                    y - 18,
                    x + 25,
                    y + 18,
                    fill="#17365d",
                    outline=""
                )

                self.map_canvas.create_text(
                    x,
                    y,
                    text=name,
                    fill="white",
                    font=("Arial", 8, "bold")
                )
