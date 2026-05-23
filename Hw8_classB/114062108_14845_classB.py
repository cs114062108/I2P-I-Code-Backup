import sys

class Node:
    def __init__(self, name, is_dir, parent=None):
        self.name = name
        self.is_dir = is_dir
        self.parent = parent
        self.children = {}

class FileTree:
    def __init__(self):
        self.root = Node("/", True, None)
        self.cwd = self.root # cwd: current working directory
   
    # !!! You can add more functions if needed !!! #

    def path_to_nodes(self, path: str):
        # TODO
        nodes = []

        # append parent nodes (recursive)
        def append_parent(node: Node):
            #"""
            if node.parent != None:
                append_parent(node.parent) # until reaches root
                nodes.append(node)
            else: # is root
                nodes.append(node)
            #"""
            """
            if node.parent != None:
                nodes.append(node.parent)
                append_parent(node.parent)
            """

        # absolute path
        if path.startswith("/"):
            nodes.append(self.root)
            parts = path[1:].split("/") if len(path) > 1 else [] # get directory names
            parts = [p for p in parts if p != ""] # for the "//" problem
            current = self.root
            for part in parts:
                """
                if part in current.children:
                    current = current.children[part] # go to child
                    nodes.append(current)
                else:
                    # directory or file not found
                    return None
                """
                if part == ".":
                    # do nothing
                    continue
                # try go back to parent
                elif part == "..":
                    if len(nodes) > 1:
                        # go back to parent
                        nodes.pop(-1)
                        current = nodes[-1]
                    else:
                        # do nothing
                        continue
                # try go into child file or directory
                else:
                    if part in current.children:
                        # go into child
                        current = current.children[part]
                        nodes.append(current)
                    else:
                        # directory or file not found, return None
                        return None

        # relative path
        else:
            append_parent(self.cwd) # get from root to cwd
            """
            # reverse to get from root to cwd
            nodes.append(self.cwd)
            append_parent(self.cwd)
            nodes.reverse()
            """
            # process relative path
            parts = path.split("/")
            parts = [part for part in parts if part != ""]
            current = self.cwd
            for part in parts:
                if part == ".":
                    # do nothing
                    continue
                # try go back to parent
                elif part == "..":
                    if len(nodes) > 1:
                        # go back to parent
                        nodes.pop(-1)
                        current = nodes[-1]
                    else:
                        # do nothing
                        continue
                # try go into child file or directory
                else:
                    if part in current.children:
                        # go into child
                        current = current.children[part]
                        nodes.append(current)
                    else:
                        # directory or file not found, return None
                        return None
        
        return nodes

    def mkdir(self, path: str): # make directory under parent
        if path.endswith('/') and len(path) > 1:
            path = path[:-1]
        idx = path.rfind('/')
        if idx == -1:
            p_path, name = ".", path
        elif idx == 0:
            p_path, name = "/", path[1:]
        else:
            p_path, name = path[:idx], path[idx+1:]
        nodes = self.path_to_nodes(p_path)
        if nodes:
            parent = nodes[-1]
            if parent.is_dir and name not in parent.children:
                parent.children[name] = Node(name, True, parent)

    def cd(self, path: str): # change current working directory
        # TODO
        # strip the ending slash
        if path.endswith("/") and len(path) > 1:
            path = path[:-1]
        nodes = self.path_to_nodes(path)
        if nodes:
            target = nodes[-1]
            if target.is_dir:
                self.cwd = target

    def ls(self): # list out the children files and directories of the current working directory
        # TODO
        fds = [] # children files and directories
        for name in self.cwd.children:
            fds.append(name)
        fds.sort()
        print(" ".join(fds))

    def touch(self, path: str): # create file under parent
        # TODO
        if path.endswith('/') and len(path) > 1:
            path = path[:-1]
        idx = path.rfind('/')
        if idx == -1:
            p_path, name = ".", path
        elif idx == 0:
            p_path, name = "/", path[1:]
        else:
            p_path, name = path[:idx], path[idx+1:]
        nodes = self.path_to_nodes(p_path)
        if nodes:
            parent = nodes[-1]        # make so not in
            if parent.is_dir and name not in parent.children:
                parent.children[name] = Node(name, False, parent) # is file

    def rm(self, path: str): # remove file under parent
        # TODO
        if path.endswith('/') and len(path) > 1:
            path = path[:-1]
        idx = path.rfind('/')
        if idx == -1:
            p_path, name = ".", path
        elif idx == 0:
            p_path, name = "/", path[1:]
        else:
            p_path, name = path[:idx], path[idx+1:]
        nodes = self.path_to_nodes(p_path)
        if nodes:
            parent = nodes[-1]        # remove so in
            if parent.is_dir and name in parent.children:
                if not parent.children[name].is_dir: # is not directory, is file
                    parent.children.pop(name)

    # Debug functions
    def print_prompt(self):
        nodes = self.path_to_nodes(".")
        path_str = "/" + "/".join([n.name for n in nodes[1:]])
        if path_str.endswith("/") and len(path_str) > 1: path_str = path_str[:-1]
        print(f"{path_str} >", end=" ", flush=True)

    def print_all(self, node=None, prefix=""):
        if node is None: node, prefix = self.root, ""
        current = prefix + ("/" + node.name if node != self.root else "")
        print(current if node.is_dir else f"{current} (file)")
        if node.is_dir:
            for k in sorted(node.children): self.print_all(node.children[k], current)

def main():
    ft = FileTree()
    # !!! Enable debug mode here !!!
    # !!! Remember to disable it when submitting !!!
    DEBUG_MODE = False
    
    while True:
        if DEBUG_MODE: ft.print_prompt()
        try:
            line = sys.stdin.readline()
            if not line:
                if DEBUG_MODE: print()
                break
        except: break

        line = line.strip()
        if not line: continue

        p = line.split()
        cmd, args = p[0], p[1:]

        if   cmd == 'mkdir' and len(args)==1: ft.mkdir(args[0])
        elif cmd == 'cd'    and len(args)==1: ft.cd(args[0])
        elif cmd == 'ls'    and len(args)==0: ft.ls()
        elif cmd == 'touch' and len(args)==1: ft.touch(args[0])
        elif cmd == 'rm'    and len(args)==1: ft.rm(args[0])
        elif cmd == 'print_all':              ft.print_all()

        if DEBUG_MODE and cmd != 'ls':
            print("--- Tree ---"); ft.print_all(); print("------------")

if __name__ == "__main__":
    main()