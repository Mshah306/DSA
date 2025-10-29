def Native(text, pattern):
    n = len(text)
    m = len(pattern)
    indices = []
    
    if m == 0:
        return list(range(n + 1))
    
    for i in range(n - m + 1):
        match = True
        for j in range(m):
            if text[i + j] != pattern[j]:
                match = False
                break
        if match:
            indices.append(i)
                
    return indices
            

if __name__ == "__main__":
    text = input("Enter the main string: ")
    pattern = input("Enter the pattern to find: ")
    
    matches = Native(text, pattern)
    
    if matches:
        print(f"Pattern found at starting indices (first character only): {matches}")
    else:
        print("Pattern not found in the text")
