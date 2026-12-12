
import json
import tkinter as tk
from tkinter import messagebox

from core.city_graph import CityGraph
from interface.dashboard import MetroRouteDashboard


def load_city_data():
    with open("database/locations.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    return data


def main():
    try:
        data = load_city_data()

        locations = data["locations"]
        roads = data["roads"]

        graph = CityGraph()

        for location in locations:
            graph.add_location(location)

        for road in roads:
            source, destination, distance, travel_time = road

            graph.add_road(
                source,
                destination,
                distance,
                travel_time
            )

        root = tk.Tk()

        app = MetroRouteDashboard(
            root,
            graph,
            locations
        )

        root.mainloop()

    except Exception as error:
        messagebox.showerror(
            "Application Error",
            str(error)
        )


if __name__ == "__main__":
    main()
