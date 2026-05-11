# AI Code Refactoring Agent

## Project Overview

An automated code refactoring toolchain built with Python, designed to scan legacy code for technical debt, generate refactoring pull requests based on modern architecture standards, and validate changes through automated unit testing.

## Core Components

- **CodeScanner** - Scans codebase for technical debt patterns
- **ArchitectureAnalyzer** - Analyzes and prioritizes issues by severity
- **RefactoringAgent** - Generates refactoring plans
- **PRGenerator** - Creates automated PR descriptions
- **TestValidator** - Validates refactoring results

## Architecture

```
CodeScannerAgent → ArchitectureAnalyzer → RefactoringAgent → PRGenerator → TestValidator
```

## Detected Issues & Refactoring Strategies

| Issue | Detection Threshold | Refactoring Strategy | Expected Outcome |
|-------|-------------------|---------------------|-----------------|
| Long Function | > 50 lines | Extract sub-functions, each does one thing | Function length ≤ 50 lines |
| High Cyclomatic Complexity | > 10 | Guard clauses + Condition decomposition + Table-driven | Complexity ≤ 10 |
| Deep Nesting | > 4 levels | Early return / Extract inner logic / Invert conditions | Nesting ≤ 3 levels |
| Missing Docstring | Public functions without docstring | Add docstrings + Configure pydocstyle/ruff for auto-checking | 100% docstring coverage |

### Refactoring Strategies Detail

**1. Long Function → Extract Sub-functions**
- Extract code blocks with independent responsibilities into private methods
- Each sub-function does only one thing
- Faster bug localization

**2. High Cyclomatic Complexity → Guard Clauses + Condition Decomposition + Table-Driven**
- Guard clauses reduce nested if-else with early returns
- Decompose complex boolean conditions into clearly named functions
- Replace large if-elif/switch blocks with dictionary mapping
- Unit tests easier to cover all branches

**3. Deep Nesting → Early Return / Extract / Invert**
- Early return to flatten control flow
- Extract inner logic as independent functions
- Invert conditions for readability
- Linearized logic flow

**4. Missing Docstring → Standardized Documentation**
- Add docstrings with parameters, return values, exceptions
- Configure pydocstyle or ruff for automatic docstring coverage checking
- Lower collaboration understanding cost

## Usage

```bash
# Install dependencies
pip install -r requirements.txt

# Run demo
python demo.py

# Run main agent
python main.py --repo-path /path/to/repository --config config.yaml
```

## Configuration

Edit `config.yaml` to customize:
- Supported languages (python, java, typescript, javascript)
- Exclude patterns for scanning
- Validation settings

## License

MIT
