import pytest
from src.agents.code_refactor_agent import (
    CodeIssue, 
    RefactoringPlan, 
    CodeScannerAgent,
    ArchitectureAnalyzerAgent,
    create_refactoring_workflow
)


def test_code_issue_creation():
    issue = CodeIssue(
        file_path="test.py",
        line_number=10,
        issue_type="code_smell",
        severity="medium",
        description="Long function"
    )
    assert issue.file_path == "test.py"
    assert issue.line_number == 10
    assert issue.issue_type == "code_smell"


def test_refactoring_plan_creation():
    plan = RefactoringPlan(
        file_path="test.py",
        original_code="def foo(): pass",
        refactored_code="def foo():\n    pass"
    )
    assert plan.file_path == "test.py"
    assert plan.test_required == True


def test_scanner_agent_initialization():
    config = {
        "llm": {"model": "gpt-4"},
        "scanner": {
            "exclude_patterns": ["node_modules/**"],
            "supported_languages": ["python"]
        }
    }
    scanner = CodeScannerAgent(config)
    assert scanner.config == config


def test_workflow_creation():
    config = {
        "llm": {"model": "gpt-4"},
        "scanner": {
            "exclude_patterns": [],
            "supported_languages": ["python"]
        },
        "validation": {
            "test_command": "pytest"
        }
    }
    workflow = create_refactoring_workflow(config)
    assert workflow is not None
