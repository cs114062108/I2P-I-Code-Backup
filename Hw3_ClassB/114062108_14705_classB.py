def pun(sentences: list, queries: list)->None:
    #Write your code here
    for (a, b) in queries:
        e = " "
        if a < len(sentences):
            for i in range(a, len(sentences)):
                s = sentences[i]
                if i == len(sentences)-1:
                    e = "\n"
                if b < len(s):
                    print(s[b], end=e)
                else:
                    print(s[len(s)-1], end=e)
            #print("\b")
        else:
            print()
    #print("\b", end="")


(line, query) = map(int, input().split())
sentences = []
queries = []
for _ in range(line):
    sentences.append(input().split())
for _ in range(query):
    queries.append(tuple(map(int, input().split())))
pun(sentences, queries)
