#1
def next_string(s):
    val_map = {'a': 0, 'b': 1, 'c': 2}
    chars = ['a', 'b', 'c']
    res = list(s)
    carry = 1
    
    for i in range(len(res) - 1, -1, -1):
        new_val = val_map[res[i]] + carry
        res[i] = chars[new_val % 3]
        carry = new_val // 3
        
    if carry:
        res.insert(0, 'a')
    return "".join(res)

#2
def previous_string(s):
    if s == 'a': 
        return "" 
        
    val_map = {'a': 0, 'b': 1, 'c': 2}
    chars = ['a', 'b', 'c']
    res = list(s)
    borrow = 1
    
    for i in range(len(res) - 1, -1, -1):
        new_val = val_map[res[i]] - borrow
        if new_val < 0:
            new_val += 3
            borrow = 1
        else:
            borrow = 0
        res[i] = chars[new_val]
        
    if borrow == 1:
        return "".join(res[1:])
    return "".join(res)


#3
def count_behind(s):
    val_map = {'a': 0, 'b': 1, 'c': 2}
    num = 0
    for char in s:
        num = num * 3 + val_map[char]
    max_num = (3 ** len(s)) - 1
    return max_num - num
    

#4
def count_containing(n, s):
    m = len(s)
    if m > n:
        return 0

    pi = [0] * m
    j = 0
    for i in range(1, m):
        while j > 0 and s[i] != s[j]:
            j = pi[j-1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j

    chars = ['a', 'b', 'c']
    dfa = [[0] * 3 for _ in range(m)]
    for i in range(m):
        for c_idx, c in enumerate(chars):
            j = i
            while j > 0 and s[j] != c:
                j = pi[j-1]
            if s[j] == c:
                j += 1
            dfa[i][c_idx] = j

    dp = [[0] * m for _ in range(n + 1)]
    dp[0][0] = 1

    for i in range(n):
        for state in range(m):
            if dp[i][state] == 0:
                continue
            for c_idx in range(3):
                nxt_state = dfa[state][c_idx]
                if nxt_state < m: 
                    dp[i+1][nxt_state] += dp[i][state]

    total_not_containing = sum(dp[n])
    return (3 ** n) - total_not_containing
if __name__ == "__main__":

    s = "abc"
    n = 5     
    
    print("Output")
    print(f"1.next string '{s}': {next_string(s)}")
    print(f"2.previous string'{s}': {previous_string(s)}")
    print(f"3. the number of strings which have the same {len(s)} '{s}': {count_behind(s)}")
    print(f"4. the number of strings of {len(s)} which contain '{s}': {count_containing(n, s)}")

