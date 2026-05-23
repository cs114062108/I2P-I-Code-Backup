from ast import literal_eval

BST_NIL = None
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left if left else BST_NIL
        self.right = right if right else BST_NIL
        
    # Your methods
    def is_nil(self):
        return self == BST_NIL
    
    def __bool__(self):
        return self != BST_NIL
        
# Your code
BST_NIL = Node(None, None, None)

def preorder(t: Node):
    if t == BST_NIL:
        return
    yield t.val
    yield from preorder(t.left)
    yield from preorder(t.right)
    
def inorder(t: Node):
    if t == BST_NIL:
        return
    yield from inorder(t.left)
    yield t.val
    yield from inorder(t.right)

def is_num(c: str):
    return ord("0") <= ord(c) <= ord("9")

def is_exp(c: str):
    return c in "+-*/"

def is_par(c: str):
    return c in "()"

def make_node(t):
    if isinstance(t, int):
        return Node(t, BST_NIL, BST_NIL)
    elif isinstance(t, tuple):
        for it in t:
            if isinstance(it, str) and is_exp(it):
                return Node(it, make_node(t[0]), make_node(t[2]))


try:
    text = input()
    #print(f"text = {text}")

    to_tree = ""
    lenth = len(text)
    for i in range(lenth):
        c = text[i]
        if is_num(c):
            to_tree += c
            if (i+1 <= lenth-1) and not(is_num(text[i+1])) and not(is_par(text[i+1])):
                to_tree += ", "
        elif is_exp(c):
            to_tree += ("'" + c + "'" + ", ")
        elif c == ")":
            to_tree += c
            if (i+1 <= lenth-1) and not(is_par(text[i+1])):
                to_tree += ", "
        else:
            to_tree += c
            
    #print(f"to_tree = {to_tree}")
    tree_arr = literal_eval(to_tree)
    #print(tree_arr)
    tree = make_node(tree_arr)
    print(" ".join([str(it) for it in preorder(tree)]))
    #print(text.replace("/", "//"))
    print(eval(text.replace("/", "//")))
except (SyntaxError, TypeError, IndexError, ValueError, RecursionError, StopIteration):
    print("WA")
#except Exception:
    #print("WA")
