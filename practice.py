s = "hello world"
words = s.split()
result = []
for word in words:
    rev = ""
    
    for ch in word:
        rev = ch + rev
    
    result.append(rev)

final = ""

for i in result:
    final += i + " "
print(final)

# check for valid parenthesis


sttri = "hello world"
