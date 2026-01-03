import ctypes
import sys
import os
SIM_LEN = 500

if len(sys.argv) != 3:
    print("Usage: python main.py <lib1.so> <lib2.so>")
    sys.exit(1)
# Loads library
if not os.path.exists(sys.argv[1]):
    raise FileNotFoundError(f"File {sys.argv[1]} not found.")
if not os.path.exists(sys.argv[2]):
    raise FileNotFoundError(f"File {sys.argv[2]} not found.")
lib1 = ctypes.CDLL(f'./{sys.argv[1]}')
lib2 = ctypes.CDLL(f'./{sys.argv[2]}')
# Inputs array of prev actions and size
lib1.alg.argtypes = [ctypes.POINTER(ctypes.c_int), ctypes.c_int]
lib1.alg.restype = ctypes.c_int
lib2.alg.argtypes = [ctypes.POINTER(ctypes.c_int), ctypes.c_int]
lib2.alg.restype = ctypes.c_int
POINTS = [
    [1, 5],
    [0, 3]
]

prev_alg1 = []
prev_alg2 = []
def update_arr(prev_actions):
    return (ctypes.c_int * len(prev_actions))(*prev_actions)

def main():
    global prev_alg1, prev_alg2
    pts1, pts2 = 0, 0
    for _ in range(SIM_LEN):
        action1 = lib1.alg(update_arr(prev_alg1), len(prev_alg1))
        action2 = lib2.alg(update_arr(prev_alg2), len(prev_alg2))
        pts1 += POINTS[action1][action2]
        pts2 += POINTS[action2][action1]
        prev_alg1.append(action2)
        prev_alg2.append(action1)
    print(f"Algorithm 1: {pts1} points")
    print(f"Algorithm 2: {pts2} points")
    file = open("results.txt", "w")
    file.write(sys.argv[1] + "  " + str(prev_alg2) + "\n")
    file.write(sys.argv[2] + "  " + str(prev_alg1) + "\n")
main()