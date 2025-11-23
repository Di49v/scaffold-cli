import argparse
from parser import parse_structure
from builder import build_tree

def main():
    parser = argparse.ArgumentParser(description="Scaffold folder/file structure from text tree")
    parser.add_argument("--structure-file", required=True, help="Path to text file containing tree")
    parser.add_argument("--target-path", required=True, help="Destination folder")
    args = parser.parse_args()

    with open(args.structure_file, "r") as f:
        lines = f.readlines()

    tree = parse_structure(lines)
    build_tree(tree, args.target_path)

if __name__ == "__main__":
    main()