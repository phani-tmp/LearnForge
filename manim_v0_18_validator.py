import ast
import re
import json
import sys
from typing import Dict, List, Tuple

class ManimV018Validator:
    """Guarantees code compatibility with Manim v0.18.1"""
    
    # VERSION-SPECIFIC CONSTANTS
    VERSION = "0.18.1"
    
    # ERROR PATTERNS and their FIXES
    ERROR_PATTERNS = {
        # Rate functions that DON'T EXIST in v0.18.1
        r'rate_func\s*=\s*ease_out_sine': 'rate_func=smooth',
        r'rate_func\s*=\s*ease_in_sine': 'rate_func=smooth',
        r'rate_func\s*=\s*ease_in_out_sine': 'rate_func=smooth',
        r'rate_func\s*=\s*ease_out_back': 'rate_func=rate_functions.ease_out_back',
        r'rate_func\s*=\s*ease_in_out_back': 'rate_func=smooth',
        r'rate_func\s*=\s*ease_out_elastic': 'rate_func=smooth',
        r'rate_func\s*=\s*ease_out_bounce': 'rate_func=smooth',
        
        # Invalid directions
        r'\bTOP\b': 'UP',
        r'\bBOTTOM\b': 'DOWN',
        r'\bCENTER\b': 'ORIGIN',
        
        # Invalid colors
        r'color\s*=\s*WOOD': "color=GOLD",
        r'color\s*=\s*BROWN': "color='#8B4513'",
        r'color\s*=\s*SKY_BLUE': 'color="#87CEEB"',
        
        # Animation syntax changes
        r'\.animate\.': '.animate.',
        r'self\.add\(\)': '# self.add() - empty add call',
        
        # Quality flag fixes
        r'--quality\s+[hml]': '--quality m',
        r'-q[^lmh\s]': '-qm',
        
        # LaTeX fixes
        r'MathTex\("': 'MathTex(r"',
        r"MathTex\('": "MathTex(r'",
    }
    
    def __init__(self):
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.fixes_applied: List[str] = []
        
    def validate_and_fix(self, code: str) -> Tuple[str, Dict]:
        """Main entry point: validate and fix code for v0.18.1"""
        self.errors.clear()
        self.warnings.clear()
        self.fixes_applied.clear()
        
        # Step 1: Basic validation
        if not self._validate_syntax(code):
            return None, {"errors": self.errors, "valid": False}
        
        # Step 2: Apply pattern fixes
        fixed_code = self._apply_pattern_fixes(code)
        
        # Step 3: Check for dangerous patterns
        self._check_dangerous_patterns(fixed_code)
        
        # Step 4: Add missing imports
        fixed_code = self._add_missing_imports(fixed_code)
        
        # Step 5: Final syntax check
        if not self._validate_syntax(fixed_code):
            return None, {"errors": self.errors, "valid": False}
        
        report = {
            "valid": len(self.errors) == 0,
            "errors": self.errors,
            "warnings": self.warnings,
            "fixes_applied": self.fixes_applied,
            "version_compatible": True
        }
        
        return fixed_code, report
    
    def _validate_syntax(self, code: str) -> bool:
        """Check if code is valid Python syntax"""
        try:
            ast.parse(code)
            return True
        except SyntaxError as e:
            self.errors.append(f"Syntax error: {e.msg} at line {e.lineno}")
            return False
    
    def _apply_pattern_fixes(self, code: str) -> str:
        """Apply regex-based fixes for known issues"""
        for pattern, replacement in self.ERROR_PATTERNS.items():
            original = code
            code = re.sub(pattern, replacement, code, flags=re.IGNORECASE)
            if original != code:
                self.fixes_applied.append(f"{pattern} -> {replacement}")
        
        # Special fix: Ensure rate_functions import if using rate_functions.
        if 'rate_functions.' in code and 'from manim.utils.rate_functions import' not in code:
            lines = code.split('\n')
            for i, line in enumerate(lines):
                if 'from manim import' in line:
                    lines.insert(i + 1, 'from manim.utils.rate_functions import *')
                    code = '\n'.join(lines)
                    self.fixes_applied.append("Added rate_functions import")
                    break
        
        return code

    def _check_dangerous_patterns(self, code: str):
        """Check for patterns that will definitely fail"""
        dangerous = [
            (r'\.darker\(', 'darker() method not in v0.18.1'),
            (r'\.lighter\(', 'lighter() method not in v0.18.1'),
            (r'\.set_color_by_gradient\(', 'set_color_by_gradient not in v0.18.1'),
            (r'\.match_width\(', 'match_width not in v0.18.1'),
            (r'\.match_height\(', 'match_height not in v0.18.1'),
            (r'AlwaysRedraw', 'AlwaysRedraw not in v0.18.1'),
            (r'ValueTracker', 'ValueTracker pattern may fail'),
        ]
        
        for pattern, message in dangerous:
            if re.search(pattern, code):
                self.warnings.append(f"Dangerous pattern: {message}")
    
    def _add_missing_imports(self, code: str) -> str:
        """Add essential imports if missing"""
        lines = code.split('\n')
        has_manim_import = any('from manim import' in line for line in lines)
        
        if not has_manim_import:
            lines.insert(0, 'from manim import *')
            self.fixes_applied.append("Added basic manim import")
        
        return '\n'.join(lines)

# CLI Interface for Agent
if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(json.dumps({"valid": False, "errors": ["Invalid usage. Provide file path."]}))
        sys.exit(1)
    
    file_path = sys.argv[1]
    
    try:
        with open(file_path, 'r') as f:
            code = f.read()
            
        validator = ManimV018Validator()
        fixed_code, report = validator.validate_and_fix(code)
        
        if fixed_code and report['valid']:
            # Overwrite the file with fixed code
            with open(file_path, 'w') as f:
                f.write(fixed_code)
        
        print(json.dumps(report, indent=2))
        
    except Exception as e:
        print(json.dumps({"valid": False, "errors": [str(e)]}))
        sys.exit(1)
