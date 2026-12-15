from PIL import Image
import numpy as np
import random
import math
def flip_random(arr, num):
    flipped = arr.copy()  # FIXED: Copy the array
    used = set()
    while len(used) < num:
        r = random.randint(0, len(arr)**2 - 1)
        if r not in used:
            used.add(r)
            row = r // 16
            col = r % 16
            flipped[row][col] = -flipped[row][col]
    return flipped
def get_random_arr(length):
    arr = np.zeros((length, length))
    for row in range(length):
        for col in range(length):
            r = random.randint(1, 2)
            arr[row][col] = 1 if r == 1 else -1
    return arr
def set_weights(arr, arr2, arr3):
    flat_arr = np.array([arr.flatten()])
    f_arr2 = np.array([arr2.flatten()])
    f_arr3 = np.array([arr3.flatten()])
    return (1/3)*((flat_arr.T @ flat_arr) + (f_arr2.T @ f_arr2) + (f_arr3.T @ f_arr3)) - np.identity(len(arr)**2)
def set_2_weights(arr, arr2):
    flat_arr = np.array([arr.flatten()])
    f_arr2 = np.array([arr2.flatten()])
    return (1/2)*((flat_arr.T @ flat_arr) + (f_arr2.T @ f_arr2)) - np.identity(len(arr)**2)
def get_energy(arr, weights):
    sum = 0
    y = arr.flatten()
    for i, row in enumerate(weights):
        for j, val in enumerate(row):
            sum += val*y[i]*y[j]
    return (-0.5)*sum
def get_sum(row, col, arr, weights):
    i = row*16 + col
    Arr = arr.flatten()
    sum = 0
    for j, wij in enumerate(weights[i]):
        sum += wij*Arr[j]
    return sum
def save(arr, name):
    img_array = np.where(arr == -1, 0, 255).astype(np.uint8)
    img = Image.fromarray(img_array, mode="L")
    scaled_img = img.resize((256, 256), resample=Image.NEAREST)
    scaled_img.save(name)
    scaled_img.show()
def get_smile():
    arr = np.ones((16, 16), dtype=np.int8)
    arr[2, 5:11] = -1
    arr[13, 5:11] = -1

    # Left and right vertical borders
    arr[5:11, 2] = -1
    arr[5:11, 13] = -1

    # Corners to round out the circle
    arr[3, 3:5] = -1
    arr[3, 11:13] = -1
    arr[4, 3] = -1
    arr[4, 12] = -1
    arr[11, 3] = -1
    arr[11, 12] = -1
    arr[12, 3:5] = -1
    arr[12, 11:13] = -1

    # Eyes
    arr[6, 5] = -1
    arr[6, 10] = -1
    arr[7, 5] = -1
    arr[7, 10] = -1

    # Smile
    arr[9, 4] = -1
    arr[9, 11] = -1
    arr[10, 5:11] = -1
    return arr
def get_frown():
    arr2 = np.ones((16, 16), dtype=np.int8)
    arr2[2, 5:11] = -1
    arr2[13, 5:11] = -1
    arr2[5:11, 2] = -1
    arr2[5:11, 13] = -1
    arr2[3, 3:5] = -1
    arr2[3, 11:13] = -1
    arr2[4, 3] = -1
    arr2[4, 12] = -1
    arr2[11, 3] = -1
    arr2[11, 12] = -1
    arr2[12, 3:5] = -1
    arr2[12, 11:13] = -1
    arr2[6, 5] = -1
    arr2[6, 10] = -1
    arr2[7, 5] = -1
    arr2[7, 10] = -1
    arr2[9, 6:10] = -1
    arr2[10, 5] = -1
    arr2[10, 10] = -1
    return arr2
def get_winky():
    arr3 = np.ones((16, 16), dtype=np.int8)
    arr3[2, 5:11] = -1
    arr3[13, 5:11] = -1
    arr3[5:11, 2] = -1
    arr3[5:11, 13] = -1
    arr3[3, 3:5] = -1
    arr3[3, 11:13] = -1
    arr3[4, 3] = -1
    arr3[4, 12] = -1
    arr3[11, 3] = -1
    arr3[11, 12] = -1
    arr3[12, 3:5] = -1
    arr3[12, 11:13] = -1
    arr3[6:8, 5:7] = -1
    arr3[6, 9:11] = -1
    arr3[7, 8] = -1
    arr3[7, 11] = -1
    arr3[9, 4] = -1
    arr3[9, 11] = -1
    arr3[10, 5:11] = -1
    return arr3

def remember(noisy_arr, weights):
    used = np.array([-1])
    r = random.randint(0, 255)
    flipped = 0
    changed = True

    while(changed):
        hold = False
        for i in range(len(noisy_arr)**2):
            r = random.randint(0, 255)
            while (r) in used:
                r = random.randint(0, 255)
            np.append(used, r)
            col = r % 16
            row = r // 16
            sum = get_sum(row, col, noisy_arr, weights)
            before = noisy_arr[row][col]
            noisy_arr[row][col] = 1 if sum > 0 else -1 # discrete flips
            flipped += 0 if noisy_arr[row][col] == before else 1
            if noisy_arr[row][col] != before:
                hold = True
        changed = hold
    print("flipped " + str(flipped) + "/10 total noisy pixels")

weights = set_2_weights(get_frown(), get_winky())
noisy_wink = flip_random(get_winky(), 10)
save(noisy_wink, "noisy wink.png")
remember(noisy_wink, weights)
save(noisy_wink, "wink remembered.png")
noisy_frown = flip_random(get_frown(), 10)
save(noisy_frown, "noisy frown.png")
remember(noisy_frown, weights)
save(noisy_frown, "frown remembered.png")