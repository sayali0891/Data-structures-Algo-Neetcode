'''
Design an algorithm to encode a list of strings to a string. The encoded string is then sent over the network and is decoded back to the original list of strings.
Eg,
Input: strs = ["Hello","World"]

Output: ["Hello","World"]

'''

def encode(list_str: list[str]) -> str:
    res = ""

    for string in list_str:        # "Hello" => "5#Hello"
        print(string)
        encoded_str = str(len(string)) + "#" + string
        res = res + encoded_str

    return res      

def decode(string : str) -> list[str]:      #   5#Hello6#World!
    res, i = [], 0

    while i < len(string):
        j = i
        while string[j] != "#":
            j += 1
        print(f"i : j = {i,j}")
        length_str = int(string[i])      # gives the length of elements of list/array
        print(f"Length of string is : {length_str}")

        start = j + 1
        end = start + length_str
        print(f"start : end = {start,end}")
        elem = string[start : end] 
        print(f"elem : {elem}")

        res.append(elem)
        i = end
    
    return res

if __name__ == "__main__":
    strs = ["Hello","World!"]
    res = encode(strs)
    print(res)
    print(decode(res))

"""
Time complexity : 
    encode : O(N) (amortized) : Visits and copies each of the N characters once into res.
    decode : O(N)             : Two-pointer scan touches every character once; slices sum to N.
"""

'''
Both the encode and decode functions have a Time Complexity of O(N) and a Space Complexity of O(N), where N is the total number of characters across all strings in the input list.
To calculate Big-O complexity, you define your input variables, trace every loop and string operation, and drop constants or lower-order terms.

Step 1: Define Your Variables

When analyzing a list of strings, using just n can be confusing because there are two sizes to track:
• m: The number of strings in the list (e.g., ["Hello", "World!"] has m = 2).
• N: The total number of characters across all strings combined (e.g., "Hello" (5) + "World!" (6) gives N = 11).
Note: Since every string adds a small header (its digits + #), the encoded string length is slightly larger than N, roughly N + 2m. Because m ≤ N (assuming mostly non-empty strings), O(N + m) simplifies to O(N).

Step 2: Time Complexity Breakdown


1. encode(list_str) → O(N)

• Looping over the list: The for string in list_str: loop runs m times.
• Operations inside the loop:
	• len(string) takes O(1) time because Python stores string lengths internally.
	• str(len(string)) converts the integer length to text. For a string of length L, the number of digits is \(\log_{10}(L)\), which is negligible compared to L.
	• res += ... copies characters to build the final string. Across all iterations, every character from the original list is copied once, taking O(N) total work.
• Important Python Caveat: Repeatedly doing res += ... inside a loop can sometimes degrade to O(N²) time in Python if the string cannot be resized in place, forcing Python to copy the entire growing res string on every step. Using a list and "".join() guarantees strict O(N) time.

2. decode(string) → O(N)

Even though there is a while loop inside another while loop, this is not O(N²) because pointers i and j only move forward and never backtrack.
• Inner loop (while string[j] != "#":): Scans the digits of the length prefix. Across the entire function run, it visits each prefix digit once.
• String slicing (string[start:end]): Slicing a substring of length L takes O(L) time because Python creates a new string copy of those characters.
• Pointer jump (i = end): i jumps straight past the characters just sliced, meaning no character in the main string is ever processed twice.
• Total Time: Summing all slices and digit scans across the entire encoded string equals the total length of the string, which is O(N).

Step 3: Space Complexity Breakdown

Space complexity measures auxiliary memory (extra memory allocated by your algorithm, excluding the input itself).

Function	Auxiliary Memory Used	Complexity
encode	Stores the output string res, which holds all N characters plus the length/delimiter headers (O(m)).	O(N)
decode	Stores the output list res containing copies of all N characters, plus pointers i and j (O(1)).	O(N)

(Note: In strict algorithm interviews, if the output itself is excluded from auxiliary space, decode still uses \(O(L_{\max})\) temporary space for slicing the longest single word, while encode uses O(1) extra variables if written with a generator/join).

Summary Table


Function	Time Complexity	Space Complexity	Why?
encode	O(N) (amortized)	O(N)	Visits and copies each of the N characters once into res.
decode	O(N)	O(N)	Two-pointer scan touches every character once; slices sum to N.


'''