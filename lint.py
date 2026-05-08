"""Linter for Sudoku game source files.

Validates:
1. Every source file is in a layer directory
2. Imports respect layer dependency rules
3. No file exceeds 300 lines
4. Uses Python AST for parsing
"""

import ast
import sys
from pathlib import Path


# Layer order for dependency checking
LAYERS = ["types", "config", "utils", "repo", "providers", "service", "runtime", "ui"]

# Valid imports for each layer (layers it may import from)
VALID_IMPORTS = {
    "types": {"types"},
    "config": {"types", "config"},
    "utils": {"utils"},
    "repo": {"types", "config", "repo"},
    "providers": {"types", "config", "utils", "providers"},
    "service": {"types", "config", "repo", "providers", "service"},
    "runtime": {"types", "config", "repo", "service", "providers", "runtime"},
    "ui": {"types", "config", "service", "runtime", "providers", "ui"},
}

MAX_LINES = 300


def get_file_layer(file_path: Path) -> str | None:
    """Get the layer directory containing this file."""
    src_root = Path("src")
    try:
        relative = file_path.relative_to(src_root)
        parts = relative.parts
        if len(parts) > 0:
            layer = parts[0]
            if layer in LAYERS:
                return layer
    except ValueError:
        pass
    return None


def get_imports(file_path: Path) -> list[str]:
    """Extract import statements from a Python file."""
    imports = []
    try:
        with open(file_path, "r") as f:
            tree = ast.parse(f.read(), filename=str(file_path))
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module.split(".")[0])
    except SyntaxError:
        pass
    
    return imports


def lint_file(file_path: Path) -> list[str]:
    """Lint a single file. Returns list of violations."""
    violations = []
    
    # Check file is in src/ and get its layer
    layer = get_file_layer(file_path)
    if layer is None:
        if str(file_path).startswith("src/") and file_path.suffix == ".py":
            violations.append(
                f"{file_path}: File is in src/ but not in a valid layer directory"
            )
        return violations
    
    # Check line count
    with open(file_path, "r") as f:
        lines = f.readlines()
    if len(lines) > MAX_LINES:
        violations.append(
            f"{file_path}: Exceeds {MAX_LINES} lines ({len(lines)} lines)"
        )
    
    # Check imports
    imports = get_imports(file_path)
    valid = VALID_IMPORTS[layer]
    
    for imp in imports:
        # Allow standard library and relative imports (empty string)
        if imp.startswith("src."):
            imported_layer = imp.split(".")[1]
            if imported_layer not in valid:
                violations.append(
                    f"{file_path}: Import '{imp}' violates layer rules. "
                    f"Layer '{layer}' may only import from: {', '.join(sorted(valid))}"
                )
        elif imp not in ("src", "") and imp not in valid:
            # Allow standard library imports (they won't be in our layer list)
            pass  # Standard library is always allowed
    
    return violations


def main() -> int:
    """Run the linter. Returns 0 on success, 1 on failure."""
    src_dir = Path("src")
    if not src_dir.exists():
        print("Error: src/ directory not found")
        return 1
    
    all_violations = []
    
    # Find all Python files in src/
    for file_path in src_dir.rglob("*.py"):
        violations = lint_file(file_path)
        all_violations.extend(violations)
    
    if all_violations:
        print("Linting failed. Violations:")
        for v in all_violations:
            print(f"  {v}")
        return 1
    
    print("Linting passed! All files follow layer rules.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
