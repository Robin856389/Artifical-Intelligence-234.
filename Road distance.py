import heapq

# Graph of Indian cities with approximate road distances (km)
graph = {
    "Delhi": {
        "Jaipur": 280,
        "Lucknow": 550,
        "Chandigarh": 250
    },
    "Jaipur": {
        "Delhi": 280,
        "Ahmedabad": 670,
        "Mumbai": 1140
    },
    "Lucknow": {
        "Delhi": 550,
        "Varanasi": 320,
        "Patna": 530
    },
    "Chandigarh": {
        "Delhi": 250,
        "Amritsar": 230
    },
    "Ahmedabad": {
        "Jaipur": 670,
        "Mumbai": 530
    },
    "Mumbai": {
        "Ahmedabad": 530,
        "Jaipur": 1140,
        "Hyderabad": 710,
        "Bangalore": 980
    },
    "Hyderabad": {
        "Mumbai": 710,
        "Bangalore": 570,
        "Chennai": 630
    },
    "Bangalore": {
        "Mumbai": 980,
        "Hyderabad": 570,
        "Chennai": 350
    },
    "Chennai": {
        "Bangalore": 350,
        "Hyderabad": 630
    },
    "Varanasi": {
        "Lucknow": 320,
        "Patna": 260
    },
    "Patna": {
        "Lucknow": 530,
        "Varanasi": 260
    },
    "Amritsar": {
        "Chandigarh": 230
    }
}


def dijkstra(graph, start):
    # Priority queue (min-heap)
    pq = []
    heapq.heappush(pq, (0, start))

    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    visited = set()

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        if current_node in visited:
            continue
        visited.add(current_node)

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return distances


# Run algorithm from Delhi
start_city = "Delhi"
shortest_paths = dijkstra(graph, start_city)

# Print results
print(f"Shortest distances from {start_city}:")
for city, dist in shortest_paths.items():
    print(f"{city} : {dist} km")