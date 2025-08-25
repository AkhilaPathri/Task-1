#Prime Number
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

#Palindrome
def is_palindrome(s):
    s = s.lower().replace(" ", "")  
    return s == s[::-1]

#Anagram
def is_anagram(str1, str2):
    return sorted(str1.replace(" ", "").lower()) == sorted(str2.replace(" ", "").lower())
        
