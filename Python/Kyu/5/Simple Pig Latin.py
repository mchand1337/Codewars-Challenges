text = 'Pig latin is cool'

def pig_it(text):

    """
    
    Move the first letter of each word to the end of it, then add "ay" to the end of the word. Leave punctuation marks untouched.

    Examples

    pig_it('Pig latin is cool') # igPay atinlay siay oolcay
    pig_it('Hello world !')     # elloHay orldway !

    
    """

    text_lst = text.split(' ')
    new_text_lst = []
    pig_latin_lst = []


    for word in text_lst:
        word = word[1:] + word[0]
        new_text_lst.append(word)

    for new_word in new_text_lst:
        if new_word not in ('!','.',',',':',';','-','?','...'):
            pig_latin_lst.append(new_word + 'ay')
        else:
            pig_latin_lst.append(new_word)

    pig_latin_result = " ".join(map(str,pig_latin_lst))

    return pig_latin_result


print(pig_it(text))

"""
text = 'Hello World !'

text_lst = text.split(' ')
new_text_lst = []
pig_latin_lst = []

print(text_lst)
print(new_text_lst)

for word in text_lst:
    print(word)
    word = word[1:] + word[0]
    new_text_lst.append(word)

for new_word in new_text_lst:
    if new_word not in ('!','.',',',':',';','-','?','...'):
        pig_latin_lst.append(new_word + 'ay')
    else:
        pig_latin_lst.append(new_word)

print(pig_latin_lst)

pig_latin_result = " ".join(map(str,pig_latin_lst))

print(pig_latin_result)

"""