def palindrome(n):
    left = 0
    right = len(n) - 1

    while left < right:
        if n[left] != n[right]:
            return False       
        left += 1              
        right -= 1             

    return True

word = input("Enter a word: ")

if palindrome(word):
    print("palindrome")
else:
    print("not palindrome")