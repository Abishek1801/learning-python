def merge_alternately(word1: str, word2: str) -> str:
    """
    Merges two strings by adding letters in alternating order, 
    starting with word1, and appending the remaining letters.
    """
    merged_string = []
    
    # 1. Determine the length of the shorter string
    # We only need to iterate up to the length of the shorter string
    min_length = min(len(word1), len(word2))
    
    # 2. Alternating Merge
    # Loop 'min_length' times, taking one character from each string
    for i in range(min_length):
        merged_string.append(word1[i])
        merged_string.append(word2[i])
        
    # 3. Append Remaining Characters
    # After the loop, the longer string might have remaining characters.
    # Python slicing handles this cleanly:
    
    # If word1 is longer (or both are equal, which results in empty slice):
    merged_string.append(word1[min_length:])
    
    # If word2 is longer (or both are equal, which results in empty slice):
    merged_string.append(word2[min_length:])
    
    # 4. Join the list of characters into a single string
    return "".join(merged_string)

# --- Example Usage ---
word1_ex1 = "abc"
word2_ex1 = "pqr"
print(f"Input 1: '{word1_ex1}', '{word2_ex1}' -> Output: '{merge_alternately(word1_ex1, word2_ex1)}'")

word1_ex2 = "ab"
word2_ex2 = "pqrs"
print(f"Input 2: '{word1_ex2}', '{word2_ex2}' -> Output: '{merge_alternately(word1_ex2, word2_ex2)}'")
# Explanation: a p b q | r s (remaining from word2)