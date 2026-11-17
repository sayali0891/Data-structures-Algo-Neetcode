'''
Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.

Two strings are anagrams if they contain the same characters, with each character appearing the same number of times, regardless of order.
'''
from collections import Counter     #Specifically designed for counting objects(dict)

# Using hashing
def valid_anagram_hashing(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    hashMapS, hashMapT = {}, {}
    for i in range(len(s)):
        hashMapS[s[i]] = 1 + hashMapS.get(s[i], 0)
        hashMapT[t[i]] = 1 + hashMapT.get(t[i], 0)

    
    print(f"hashMapS : {hashMapS}")
    print(f"hashMapT : {hashMapT}")

    for key in hashMapS :
        print("key : ",key)
        if hashMapS[key] != hashMapT.get(key, 0):
            return False

    return True


def  valid_anagram_sorting(s: str, t: str) -> bool:
    return sorted(s) == sorted(t)  

def  valid_anagram_counter(s: str, t: str) -> bool:
    return Counter(s) == Counter(t)


if __name__ == "__main__":
    str1 = "jar"
    str2 = "jam"
    print(valid_anagram_hashing(str1, str2))
    print(valid_anagram_sorting(str1, str2))
    print(valid_anagram_counter(str1, str2))