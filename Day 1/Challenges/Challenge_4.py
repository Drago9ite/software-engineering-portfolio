def is_palindrome(text):
    new_text = ""
    orignal_text = text.lower().replace(" ","")

    for letter in range(len(orignal_text)-1,-1,-1):
            new_text = new_text + orignal_text[letter]

    if orignal_text == new_text:
        return True
    else:
        return False

print(is_palindrome("Never Odd Or Even"))
