MOD = 10**9 + 7

def count_passwords(n):
    odd_positions = (n + 1) // 2 
    even_positions = n // 2
    
    vowels = 5
    consonants = 4
    
    result = pow(vowels, odd_positions, MOD) * pow(consonants, even_positions, MOD)
    result %= MOD
    
    return result

n = int(input())

result = count_passwords(n)
print(result)