import os
import ast
from typing import List, Dict, Any
from pathlib import Path


class CodeParser:
    def __init__(self):
        self.supported_extensions = {
            '.py': self._parse_python,
            '.java': self._parse_java,
            '.ts': self._parse_typescript,
            '.js': self._parse_javascript
        }
    
    def parse_file(self, file_path: str) -> Dict[str, Any]:
        ext = Path(file_path).suffix
        if ext not in self.supported_extensions:
            return {"error": f"Unsupported file type: {ext}"}
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        parser = self.supported_extensions[ext]
        return parser(content, file_path)
    
    def _parse_python(self, content: str, file_path: str) -> Dict[str, Any]:
        try:
            tree = ast.parse(content)
            result = {
                "file_path": file_path,
                "language": "python",
                "functions": [],
                "classes": [],
                "imports": [],
                "complexity_metrics": {}
            }
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    result["functions"].append({
                        "name": node.name,
                        "line_start": node.lineno,
                        "line_end": node.end_lineno,
                        "args": [arg.arg for arg in node.args.args],
                        "complexity": self._calculate_complexity(node)
                    })
                elif isinstance(node, ast.ClassDef):
                    result["classes"].append({
                        "name": node.name,
                        "line_start": node.lineno,
                        "line_end": node.end_lineno,
                        "methods": [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
                    })
                elif isinstance(node, ast.Import):
                    result["imports"].extend([alias.name for alias in node.names])
                elif isinstance(node, ast.ImportFrom):
                    result["imports"].append(f"{node.module}")
            
            result["complexity_metrics"] = {
                "total_functions": len(result["functions"]),
                "total_classes": len(result["classes"]),
                "avg_function_complexity": sum(f["complexity"] for f in result["functions"]) / max(len(result["functions"]), 1),
                "max_function_complexity": max((f["complexity"] for f in result["functions"]), default=0)
            }
            
            return result
            
        except SyntaxError as e:
            return {"error": f"Syntax error in {file_path}: {str(e)}"}
    
    def _parse_java(self, content: str, file_path: str) -> Dict[str, Any]:
        return {
            "file_path": file_path,
            "language": "java",
            "content_preview": content[:500]
        }
    
    def _parse_typescript(self, content: str, file_path: str) -> Dict[str, Any]:
        return {
            "file_path": file_path,
            "language": "typescript",
            "content_preview": content[:500]
        }
    
    def _parse_javascript(self, content: str, file_path: str) -> Dict[str, Any]:
        return {
            "file_path": file_path,
            "language": "javascript",
            "content_preview": content[:500]
        }
    
    def _calculate_complexity(self, node: ast.AST) -> int:
        complexity = 1
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.For, ast.While, ast.ExceptHandler)):
                complexity += 1
            elif isinstance(child, ast.BoolOp):
                complexity += len(child.values) - 1
        return complexity


class FileScanner:
    def __init__(self, exclude_patterns: List[str] = None):
        self.exclude_patterns = exclude_patterns or []
    
    def scan_directory(self, directory: str, extensions: List[str] = None) -> List[str]:
        if extensions is None:
            extensions = ['.py', '.java', '.ts', '.js']
        
        files = []
        for root, dirs, filenames in os.walk(directory):
            dirs[:] = [d for d in dirs if not self._should_exclude(d)]
            
            for filename in filenames:
                if self._should_exclude(filename):
                    continue
                
                if any(filename.endswith(ext) for ext in extensions):
                    files.append(os.path.join(root, filename))
        
        return files
    
    def _should_exclude(self, path: str) -> bool:
        for pattern in self.exclude_patterns:
            if pattern in path:
                return True
        return False


class TechnicalDebtDetector:
    def __init__(self):
        self.debt_patterns = {
            "long_function": {
                "description": "Function too long (exceeds 50 lines)",
                "severity": "medium",
                "threshold": 50
            },
            "high_complexity": {
                "description": "High cyclomatic complexity",
                "severity": "high",
                "threshold": 10
            },
            "deep_nesting": {
                "description": "Deep nesting level",
                "severity": "medium",
                "threshold": 4
            },
            "missing_docstring": {
                "description": "Missing docstring",
                "severity": "low",
                "threshold": 0
            }
        }
    
    def detect_debt(self, parsed_code: Dict[str, Any]) -> List[Dict[str, Any]]:
        issues = []
        
        for func in parsed_code.get("functions", []):
            line_count = func["line_end"] - func["line_start"]
            if line_count > self.debt_patterns["long_function"]["threshold"]:
                issues.append({
                    "file_path": parsed_code["file_path"],
                    "line_number": func["line_start"],
                    "issue_type": "long_function",
                    "severity": "medium",
                    "description": f"Function '{func['name']}' is {line_count} lines long"
                })
            
            if func["complexity"] > self.debt_patterns["high_complexity"]["threshold"]:
                issues.append({
                    "file_path": parsed_code["file_path"],
                    "line_number": func["line_start"],
                    "issue_type": "high_complexity",
                    "severity": "high",
                    "description": f"Function '{func['name']}' has complexity of {func['complexity']}"
                })
        
        return issues
