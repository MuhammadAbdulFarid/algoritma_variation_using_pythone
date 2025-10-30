import heapq

def dijkstra(graph, start):
    # Menyimpan jarak terpendek dari start ke setiap node.
    # Inisialisasi semua jarak sebagai tak terhingga (float('inf')), kecuali node start.
    shortest_paths = {node: float('inf') for node in graph}
    shortest_paths[start] = 0

    # Priority queue untuk memilih node dengan jarak terpendek
    # Format: [(jarak, node)]
    priority_queue = [(0, start)] 

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        # Jika jarak yang diambil lebih besar dari yang sudah tercatat, abaikan.
        # Ini terjadi jika kita menemukan jalur yang lebih pendek sebelumnya.
        if current_distance > shortest_paths[current_node]:
            continue

        # Perbarui jarak ke tetangga node (Relaksasi)
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            
            # Jika jalur baru ini lebih pendek dari jalur yang tercatat sebelumnya
            if distance < shortest_paths[neighbor]:
                shortest_paths[neighbor] = distance
                # Masukkan/perbarui tetangga ke priority queue dengan jarak baru
                heapq.heappush(priority_queue, (distance, neighbor))

    return shortest_paths

# Representasi graf sebagai adjacency list: {node: {neighbor: weight, ...}}
graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

# Penggunaan
start_node = 'A'
shortest_distances = dijkstra(graph, start_node)
print(f"Shortest paths from {start_node}: {shortest_distances}")