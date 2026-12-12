
import heapq


class CityGraph:

    def __init__(self):
        self.adjacency_list = {}

    # Add a new location
    def add_location(self, location):

        location = location.strip()

        if location and location not in self.adjacency_list:
            self.adjacency_list[location] = {}

    # Add a road between two locations
    def add_road(self, source, destination, distance, travel_time):

        if distance <= 0 or travel_time <= 0:
            raise ValueError("Distance and time must be positive.")

        self.add_location(source)
        self.add_location(destination)

        self.adjacency_list[source][destination] = {
            "distance": distance,
            "time": travel_time
        }

        self.adjacency_list[destination][source] = {
            "distance": distance,
            "time": travel_time
        }

    # Dijkstra's shortest path algorithm
    def shortest_path(self, start, end, weight="distance"):

        if start not in self.adjacency_list:
            return None, float("inf")

        if end not in self.adjacency_list:
            return None, float("inf")

        if weight not in ("distance", "time"):
            raise ValueError("Weight must be distance or time.")

        distances = {
            location: float("inf")
            for location in self.adjacency_list
        }

        previous = {}

        distances[start] = 0

        priority_queue = [(0, start)]

        while priority_queue:

            current_distance, current_location = (
                heapq.heappop(priority_queue)
            )

            if current_distance > distances[current_location]:
                continue

            if current_location == end:
                break

            for neighbor, road in self.adjacency_list[
                current_location
            ].items():

                new_distance = (
                    current_distance + road[weight]
                )

                if new_distance < distances[neighbor]:

                    distances[neighbor] = new_distance

                    previous[neighbor] = current_location

                    heapq.heappush(
                        priority_queue,
                        (new_distance, neighbor)
                    )

        if distances[end] == float("inf"):
            return None, float("inf")

        # Reconstruct the shortest path
        path = []
        current = end

        while current != start:
            path.append(current)
            current = previous[current]

        path.append(start)
        path.reverse()

        return path, distances[end]

    # Display all locations
    def get_locations(self):
        return list(self.adjacency_list.keys())
