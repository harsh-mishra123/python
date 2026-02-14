def is_palindrome(str):
    cleaned_str = ''.join(str.split()).lower()
    print(cleaned_str[::-1])
    
is_palindrome("hello")
    
