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

class Stack:
    def __init__(self):
        self.arr = []
        self.p = 0
    def push(self, x):
        self.p += 1
        self.arr.append(x)
    def pop(self):
        if self.p > 0:
            self.p -= 1
            return self.arr.pop(self.p)
        return None
    def top(self):
        if self.p > 0:
            return self.arr[self.p - 1]
        return 0
    def size(self):
        return self.p
    def __bool__(self):
        return self.p > 0
    def __repr__(self):
        return repr(self.arr)
        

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

def is_op(c: str):
    return c in "+-*/"

def a_oper_b(a: int, op: str, b: int):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a // b
    else:
        return None
    

def main():
    formula = input()
    answer = 0
    in_par_ans = 0; prev_par_ans = 0
    nums = Stack()
    num = 0; n = 0
    ops = Stack()
    nodes = Stack()
    i = 0
    lenth = len(formula)
    while (i < lenth):
        #print(f"nums = {nums}")
        #print(f"ops = {ops}")
        c = formula[i]
        if is_op(c) or c == "(": # operator or left bracket
            ops.push(c)
        elif c == ")": # right bracket
            if ops.top() == "(": ops.pop() # remove left bracket
            if ops and is_op(ops.top()):
                op = ops.top()
                #print("operating")
                
                in_par_ans = nums.top()
                nums.pop()
                prev_par_ans = nums.top()
                nums.pop()
                merged_ans = a_oper_b(prev_par_ans, op, in_par_ans)
                nums.push(merged_ans)
                #prev_par_ans = a_oper_b(prev_par_ans, op, in_par_ans)
                #in_par_ans = prev_par_ans
                #nums.push(in_par_ans)
                
                in_par_node = nodes.top()
                nodes.pop()
                prev_par_node = nodes.top()
                nodes.pop()
                merged_node = Node(op, prev_par_node, in_par_node)
                nodes.push(merged_node)
                
                ops.pop() # remove operator
        elif is_num(c):
            num = 0
            while is_num(c): # read out full number
                n = int(c)
                num = 10*num + n
                i += 1
                if i >= lenth: break
                c = formula[i]
            i -= 1
            num_node = Node(num, BST_NIL, BST_NIL)
            if ops and is_op(ops.top()):
                op = ops.top()

                in_par_ans = nums.top()
                nums.pop()
                merged_ans = a_oper_b(in_par_ans, op, num)
                nums.push(merged_ans)

                in_par_node = nodes.top()
                nodes.pop()
                merged_node = Node(op, in_par_node, num_node)
                nodes.push(merged_node)

                ops.pop() # remove operator
            elif not ops: # first number
                nums.push(num)
                nodes.push(num_node)
            elif ops.top() == "(": # one more pair of parentheses
                nums.push(num)
                nodes.push(num_node)
            #nums.push(num)
            #nodes.push(Node(num, BST_NIL, BST_NIL))
        i += 1
    
    if nodes.size() == 1:
        answer_tree = nodes.top()
    print(" ".join([str(it) for it in preorder(answer_tree)]))
    
    if nums.size() == 1:
        answer = nums.top()
    print(answer)
            

if __name__ == "__main__":
    main()
