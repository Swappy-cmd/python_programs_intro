text = "hello world how are u new delhi is the capital of india bangalore is a capital of karnataka karnataka is india india is the world world is good good is maggie maggie is yellow yellow is pee pee is yucky yucky is ur mom"
print(text)

words = text.split()
print("Total number of words:", len(words))

counts = {}  
for word in words:  
    if word in counts:  
        counts[word] += 1
    else:
        counts[word] = 1

for word, count in counts.items():
    print(word, count)

searchword = input("\nEnter the word to search: ")
if searchword in text:
    print(f"{searchword} found in paragraph")
else:
    print(f"{searchword}!!! Word not found in paragraph")
