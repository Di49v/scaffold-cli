def parse_structure(lines):
    """
    Convert a text tree into nested dict.
    Example input lines:
        project/
        ├── src/
        │   ├── main.cpp
        │   └── utils.cpp
        └── README.md
    """
    tree = {}
    stack = [(tree, -1)]  # (current_dict, indent_level)

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue

        indent = len(line) - len(stripped)
        name = stripped.replace("├──", "").replace("└──", "").replace("│", "").strip()

        # file or folder?
        is_folder = name.endswith("/")
        node = {} if is_folder else None

        # find parent at correct indent
        while stack and stack[-1][1] >= indent:
            stack.pop()
        parent, _ = stack[-1]
        parent[name] = node

        if is_folder:
            stack.append((node, indent))

    return tree