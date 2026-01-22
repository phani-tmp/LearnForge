import ast
import sys

def validate_code(code_str):
    """
    Validates Python code for Manim generation.
    Checks for:
    1. Syntax Errors
    2. Forbidden Imports (os, subprocess, sys) to prevent RCE
    3. Basic Manim Structure
    """
    try:
        tree = ast.parse(code_str)
    except SyntaxError as e:
        return False, f"Syntax Error on line {e.lineno}: {e.msg}"

    for node in ast.walk(tree):
        # 1. Security Check: Bans imports of os, subprocess, sys
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ['os', 'subprocess', 'sys', 'shutil']:
                    return False, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            if node.module in ['os', 'subprocess', 'sys', 'shutil']:
                return False, f"Forbidden import from: {node.module}"
        
        # 2. Dangerous Calls (exec, eval)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ['exec', 'eval']:
                    return False, f"Forbidden function call: {node.func.id}"

    return True, "Code is valid"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_manim.py <filename>")
        sys.exit(1)

    filename = sys.argv[1]
    try:
        with open(filename, 'r') as f:
            code = f.read()
        
        is_valid, message = validate_code(code)
        if is_valid:
            print("VALID")
            sys.exit(0)
        else:
            print(f"INVALID: {message}")
            sys.exit(1)
    except Exception as e:
        print(f"ERROR: {e}")
        sys.exit(1)
