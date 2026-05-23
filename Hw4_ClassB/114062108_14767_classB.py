from ast import literal_eval

def gen(tree: tuple):
    if tree:
        yield tree[0]
        for t in tree[1]:
            yield from gen(tuple(t))
    
    """
    The tree is a tuple (data, [child1, child2, ...])
    Each child is its own tree
    The list of childs can be empty.
    """


genVar = gen(literal_eval(input()))
while True:
    try:
        print(next(genVar))
    except StopIteration:
        break