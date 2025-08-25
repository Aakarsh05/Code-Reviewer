# backend/ast_parser.py
import tree_sitter_languages

def parse_code(code: str, language: str = "python"):
    parser = tree_sitter_languages.get_parser(language)
    tree = parser.parse(bytes(code, "utf8"))
    root = tree.root_node

    extracted = {"functions": [], "loops": [], "imports": []}

    def walk(node):
        if node.type == "function_definition":
            extracted["functions"].append(node.text.decode("utf-8"))
        elif node.type in ["for_statement", "while_statement"]:
            extracted["loops"].append(node.text.decode("utf-8"))
        elif node.type == "import_statement":
            extracted["imports"].append(node.text.decode("utf-8"))

        for child in node.children:
            walk(child)

    walk(root)
    return extracted


if __name__ == "__main__":
    code = """
import os

def login(user):
    for i in range(10):
        print(i)
"""
    print(parse_code(code, "python"))
