from stack import stack
def reverse_word_in_string(word):
    s=stack()
    for words in word:
        s.push(words)
    return s
print(reverse_word_in_string('hello world'))

