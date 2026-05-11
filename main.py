import click
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
from src.agents.code_refactor_agent import run_agent
import yaml
import os


console = Console()


@click.command()
@click.option('--repo-path', required=True, help='Path to the code repository to analyze')
@click.option('--config', default='config.yaml', help='Path to configuration file')
@click.option('--output', default='./output', help='Output directory for results')
@click.option('--enable-auto-pr', is_flag=True, help='Enable automatic PR creation')
def main(repo_path, config, output, enable_auto_pr):
    console.print("[bold blue]Code Refactoring Agent[/bold blue]")
    console.print(f"Repository: {repo_path}")
    console.print(f"Config: {config}")
    console.print("")
    
    if not os.path.exists(repo_path):
        console.print(f"[red]Error: Repository path {repo_path} does not exist[/red]")
        return
    
    if not os.path.exists(config):
        console.print(f"[red]Error: Config file {config} does not exist[/red]")
        return
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("[green]Analyzing codebase...", total=None)
        
        try:
            result = run_agent(repo_path, config)
            
            progress.update(task, description="[green]Analysis complete![/green]")
            
            display_results(result)
            
            if enable_auto_pr:
                console.print("[yellow]Auto PR creation enabled[/yellow]")
                
        except Exception as e:
            progress.update(task, description=f"[red]Error: {str(e)}[/red]")
            console.print(f"[red]Error during analysis: {str(e)}[/red]")


def display_results(result):
    console.print("\n[bold]Analysis Results[/bold]")
    
    table = Table(title="Technical Debt Issues Found")
    table.add_column("File", style="cyan")
    table.add_column("Line", style="magenta")
    table.add_column("Type", style="green")
    table.add_column("Severity", style="red")
    table.add_column("Description", style="white")
    
    for issue in result.get('issues', []):
        table.add_row(
            issue.file_path,
            str(issue.line_number),
            issue.issue_type,
            issue.severity,
            issue.description[:50] + "..." if len(issue.description) > 50 else issue.description
        )
    
    console.print(table)
    
    console.print(f"\n[bold]Refactoring Plans:[/bold] {len(result.get('refactoring_plans', []))}")
    console.print(f"[bold]PR Description:[/bold] {result.get('pr_description', 'Not generated')[:100]}...")
    console.print(f"[bold]Test Results:[/bold] {result.get('test_results', {})}")


if __name__ == '__main__':
    main()
