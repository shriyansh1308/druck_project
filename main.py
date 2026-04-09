import struct
import numpy as np


# STEP 1: Detect binary STL
def is_binary_stl(file_path):
    with open(file_path, 'rb') as f:
        f.seek(0, 2)
        file_size = f.tell()
        f.seek(80)

        num_triangles = int.from_bytes(f.read(4), 'little')
        expected_size = 80 + 4 + num_triangles * 50

        return file_size == expected_size


# STEP 2: Read triangles
def read_binary_stl(file_path):
    triangles = []

    with open(file_path, 'rb') as f:
        f.read(80)  # header
        num_triangles = struct.unpack('<I', f.read(4))[0]

        print("Number of triangles:", num_triangles)

        for _ in range(num_triangles):
            f.read(12)  # skip normal

            v1 = struct.unpack('<3f', f.read(12))
            v2 = struct.unpack('<3f', f.read(12))
            v3 = struct.unpack('<3f', f.read(12))

            triangles.append((v1, v2, v3))

            f.read(2)  # skip attribute

    return triangles


# STEP 3: Volume calculation
def triangle_volume(v1, v2, v3):
    v1 = np.array(v1)
    v2 = np.array(v2)
    v3 = np.array(v3)

    return np.dot(v1, np.cross(v2, v3)) / 6.0


def compute_total_volume(triangles):
    total_volume = 0.0

    for v1, v2, v3 in triangles:
        total_volume += triangle_volume(v1, v2, v3)

    return abs(total_volume)


# STEP 4: Bounding box
def compute_bounding_box(triangles):
    xs, ys, zs = [], [], []

    for v1, v2, v3 in triangles:
        for v in (v1, v2, v3):
            xs.append(v[0])
            ys.append(v[1])
            zs.append(v[2])

    return min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)


# ================= MAIN =================
file_path = "DrucksShoe.stl"

# Check STL type
if not is_binary_stl(file_path):
    print("ASCII STL not supported in this version.")
    exit()

# Load triangles
triangles = read_binary_stl(file_path)
print("Triangles loaded:", len(triangles))


# ===== RESULTS =====
print("\n=== RESULTS ===")

# Volume
volume = compute_total_volume(triangles)
print("Volume:", volume, "mm^3")

# Bounding boximport struct
import numpy as np


# ================= TASK 1 =================
# Detect binary STL
def is_binary_stl(file_path):
    with open(file_path, 'rb') as f:
        f.seek(0, 2)
        file_size = f.tell()
        f.seek(80)

        num_triangles = int.from_bytes(f.read(4), 'little')
        expected_size = 80 + 4 + num_triangles * 50

        return file_size == expected_size


# Read STL
def read_binary_stl(file_path):
    triangles = []

    with open(file_path, 'rb') as f:
        f.read(80)
        num_triangles = struct.unpack('<I', f.read(4))[0]

        print("Number of triangles:", num_triangles)

        for _ in range(num_triangles):
            f.read(12)  # normal

            v1 = struct.unpack('<3f', f.read(12))
            v2 = struct.unpack('<3f', f.read(12))
            v3 = struct.unpack('<3f', f.read(12))

            triangles.append((v1, v2, v3))

            f.read(2)

    return triangles


# Volume calculation
def triangle_volume(v1, v2, v3):
    v1 = np.array(v1)
    v2 = np.array(v2)
    v3 = np.array(v3)

    return np.dot(v1, np.cross(v2, v3)) / 6.0


def compute_total_volume(triangles):
    total_volume = 0.0
    for v1, v2, v3 in triangles:
        total_volume += triangle_volume(v1, v2, v3)

    return abs(total_volume)


# ================= TASK 2 =================
# Bounding box
def compute_bounding_box(triangles):
    xs, ys, zs = [], [], []

    for v1, v2, v3 in triangles:
        for v in (v1, v2, v3):
            xs.append(v[0])
            ys.append(v[1])
            zs.append(v[2])

    return min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)


# ================= TASK 3 =================
# Print time estimation
def estimate_print_time(minX, maxX, minY, maxY, layers, speed):
    length = maxX - minX
    width = maxY - minY

    # Approximate perimeter
    perimeter = 2 * (length + width)

    # Total path length
    total_path = perimeter * layers

    # Time in seconds
    time_seconds = total_path / speed

    return time_seconds, perimeter, total_path


# ================= MAIN =================
file_path = "DrucksShoe.stl"

if not is_binary_stl(file_path):
    print("ASCII STL not supported.")
    exit()

triangles = read_binary_stl(file_path)
print("Triangles loaded:", len(triangles))


print("\n=== RESULTS ===")

# TASK 1: Volume
volume = compute_total_volume(triangles)
print("Volume:", volume, "mm^3")


# TASK 2: Bounding box
minX, maxX, minY, maxY, minZ, maxZ = compute_bounding_box(triangles)

print("\nBounding Box:")
print("X:", minX, "to", maxX)
print("Y:", minY, "to", maxY)
print("Z:", minZ, "to", maxZ)

height = maxZ - minZ
layers = int(height // 0.2)

print("\nModel Height:", height, "mm")
print("Layer Count:", layers)


# TASK 3: Print time
speed = 60  # mm/s

time_sec, perimeter, total_path = estimate_print_time(
    minX, maxX, minY, maxY, layers, speed
)

hours = int(time_sec // 3600)
minutes = int((time_sec % 3600) // 60)

print("\n=== PRINT TIME ESTIMATION ===")
print("Approx perimeter per layer:", perimeter, "mm")
print("Total path length:", total_path, "mm")
print("Estimated Time:", hours, "hours", minutes, "minutes")
minX, maxX, minY, maxY, minZ, maxZ = compute_bounding_box(triangles)

print("\nBounding Box:")
print("X:", minX, "to", maxX)
print("Y:", minY, "to", maxY)
print("Z:", minZ, "to", maxZ)

# Height and layers
height = maxZ - minZ
layer_height = 0.2
layers = int(height // layer_height)

print("\nModel Height:", height, "mm")
print("Layer Count (0.2mm):", layers)