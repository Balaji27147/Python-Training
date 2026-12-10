text1 = "paper"
text2 = "title"
dict1 = {}
dict2 = {}
answer = True
if len(text1) != len(text2):
    answer = False
else:
    for i in range(len(text1)):
        if text1[i] in dict1:
            if dict1[text1[i]] != text2[i]:
                answer = False
                break
        else:
            dict1[text1[i]] = text2[i]

        if text2[i] in dict2:
            if dict2[text2[i]] != text1[i]:
                answer = False
                break
        else:
            dict2[text2[i]] = text1[i]
print("Is Isomorphic:", answer)
