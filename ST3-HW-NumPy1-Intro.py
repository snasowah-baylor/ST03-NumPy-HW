#import module
import numpy as np

# Step 1: Create & display a 5x4 array of all 3s
print("----------------------------------------------- STEP ONE -----------------------------------------------")
arr1 = np.full((5, 4), 3)
print(arr1)

print()


# Step 2: Create & display a 1D array with a range from 0 to 95 (inclusive) where each number increases by 5
print("----------------------------------------------- STEP TWO -----------------------------------------------")
arr2 = np.arange(0, 100, 5)

print()


# Step 3: Change the layout of the above array to be 5x4, store it in a new array & display
print("----------------------------------------------- STEP THREE -----------------------------------------------")
arr3 = arr2.reshape(5, 4)
print(arr3)

print()


# Step 4: Multiply every element of the above array by 4 and store the new values in a different array & display
print("----------------------------------------------- STEP FOUR -----------------------------------------------")
arr4 = arr3 * 4
print(arr4)

print()


# Step 5: Multiply your array from step one by your array from step 2 and display
print("----------------------------------------------- STEP FIVE -----------------------------------------------")
# result5 = arr1 * arr2
# print(result5)

# This errored out... why? Display the error message below, as well as a more detailed explanation.
# Error message:
#    result5 = arr1 * arr2
#              ~~~~~^~~~~~
# ValueError: operands could not be broadcast together with shapes (5,4) (20,)

# Explanation:
#   NumPy multiplies arrays element by element, so their shapes must be compatible
#   under the broadcasting rules. NumPy compares shapes starting from the last dimension.
#   Two dimensions are compatible only if they are equal or one of them is 1.
#   Here the last dimension of arr1 is 4 and the only dimension of arr2 is 20.
#   They are not equal and neither is 1, so NumPy cannot line up the elements.
#   Both arrays hold 20 values, but NumPy does not reshape an array on its own
#   to make an operation work.

print()


# Step 6: Comment out your code from Step 5. Multiply your array from step 1 by your array from step 3 & display
print("----------------------------------------------- STEP SIX -----------------------------------------------")
result6 = arr1 * arr3
print(result6)

print()


# This worked! Why? Explain why this worked even though the arrays originated from different shapes.
# arr3 started as the 1D array arr2 with shape (20,), but reshape(5, 4) turned it into
# a 5x4 array. arr1 is also 5x4. When two arrays have exactly the same shape,
# NumPy pairs every element with the element in the same position:
# arr1[i][j] * arr3[i][j]. The original shape doesn't matter.
# Only the shape at the time of the operation does, and both are now (5, 4).

print()