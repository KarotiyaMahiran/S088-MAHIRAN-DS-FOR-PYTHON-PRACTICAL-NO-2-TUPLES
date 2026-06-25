# CREATING NESTED TUPLE
POKEMON1 = ("PIKACHU", 25)
POKEMON2 = ("BLASTOISE", 9)
POKEMON3 = ("BULBASAUR", 1)

nested_tuple = (POKEMON1, POKEMON2, POKEMON3)
print("NESTED TUPLE:", nested_tuple)

# 2. Indexing
print("PIKACHU:", nested_tuple[0])
print("BLASTOISE:", nested_tuple[1][0])

# 3. Negative indexing
print("Last Pokemon:", nested_tuple[-1])
print("Last Pokemon Name:", nested_tuple[-1][0])

# 4. Loop through the nested tuple
print("\nAll POKEMON:")
for pokemon in nested_tuple:
    print(f"Pokemon Name: {pokemon[0]}, Code: {pokemon[1]}")
    
# 5. Reverse the tuple
reversed_tuple = nested_tuple[::-1]
print("\nReversed Tuple:", reversed_tuple)

# 6. Slice the tuple (first two Pokemon)
sliced_tuple = nested_tuple[0:2]
print("Sliced Tuple (first two Pokemon):", sliced_tuple)

# 7. Concatenate another Pokemon tuple
POKEMON4 = ("CHARIZARD", 6)
updated_tuple = nested_tuple + (POKEMON4,)
print("After Concatenation:", updated_tuple)

# 8. Demonstrate immutability
try:
    nested_tuple[0][1] = 999  # Trying to change Pikachu's code
except TypeError as e:
    print("\nTuple Immutability Test: Error occurred ->", e)



#2b Original nested tuple of Pokemon

    
nested_tuple = (
    ("PIKACHU", 25),
    ("BLASTOISE", 9),
    ("BULBASAUR", 1)
)

# Sorting the nested tuple by Pokemon code (index 1)
sorted_pokemon = sorted(nested_tuple, key=lambda x: x[1])

# Display the sorted result
print("Sorted Pokemon:", sorted_pokemon)






#2c # Original Pokemon list
original_list = ["PIKACHU", "BLASTOISE", "BULBASAUR", "CHARIZARD"]

# Method 1: Using slicing
copy1 = original_list[:]

# Method 2: Using list() constructor
copy2 = list(original_list)

# Method 3: Using copy() method
copy3 = original_list.copy()

# Print all lists
print("Original Pokemon List:", original_list)
print("Copy using slicing:", copy1)
print("Copy using list():", copy2)
print("Copy using copy():", copy3)


#2d

# Create a Pokemon tuple
pokemon = ("PIKACHU", 25)

# Try to modify an element in the tuple
try:
    pokemon[1] = 999  # Attempt to change the Pokemon code
except TypeError as e:
    print("Tuple is immutable! Error:", e)










