import os

def build_tree(tree, root):
    for name, node in tree.items():
        path = os.path.join(root, name.rstrip("/"))
        if node is None:  # file
            open(path, "w").close()
        else:  # folder
            os.makedirs(path, exist_ok=True)
            build_tree(node, path)