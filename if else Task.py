def count_vowels_consonants(text):
    vowels = "aeiou"
    vowel_count = 0
    consonant_count = 0
    
    for char in text.lower():
        if char.isalpha():  # Check only alphabets
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
                
    return vowel_count, consonant_count

# Example usage
sentence = "Python Functions are powerful"
vowels, consonants = count_vowels_consonants(sentence)
print(f"Vowels: {vowels}, Consonants: {consonants}")