
def is_palindrome(string):
    left = 0
    right = len(string) - 1 # last index of the string
    while left < right:
        if string[left] != string[right]:
            return False
        else:
            left += 1
            right -= 1
    return print("The string is a palindrome")  

print(is_palindrome("hello"))  
#print(string)
#print(len(string))