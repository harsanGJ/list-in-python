def match_word(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word)>1 and word[0]==word[-1]:
            ctr+=1
            lst.append(word)
    print("list of words with first and last charseter same is ", lst)
    return ctr

count = match_word(["abc","cfc","xyz","aba","1221"])
print("number fo words are",count)