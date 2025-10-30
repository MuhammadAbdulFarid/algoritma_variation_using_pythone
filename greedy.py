import heapq

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

def build_huffman_tree(text):
    # Hitung frekuensi setiap karakter
    freq = {}
    for char in text:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

    # Buat min-heap
    priority_queue = [Node(char, freq[char]) for char in freq]
    heapq.heapify(priority_queue)

    while len(priority_queue) > 1:
        # Ambil dua node dengan frekuensi terendah
        left = heapq.heappop(priority_queue)
        right = heapq.heappop(priority_queue)
    # Buat simpul internal
        internal_node = Node(None, left.freq + right.freq)
        internal_node.left = left
        internal_node.right = right

        # Masukkan simpul internal kembali ke dalam heap
        heapq.heappush(priority_queue, internal_node)

    # Hanya ada satu simpul yang tersisa, yaitu pohon Huffman
    return priority_queue[0]

def generate_codes(root, current_code="", codes={}):
    if root is None:
        return

    # Jika simpul adalah daun, simpan kode
    if root.char is not None:
        codes[root.char] = current_code
        return

    # Rekursif ke kiri dan kanan
    generate_codes(root.left, current_code + '0', codes)
    generate_codes(root.right, current_code + '1', codes)

    return codes

# Penggunaan
text = "This is an example for huffman encoding"
huffman_tree_root = build_huffman_tree(text)
huffman_codes = generate_codes(huffman_tree_root)
print("Huffman Codes:", huffman_codes)