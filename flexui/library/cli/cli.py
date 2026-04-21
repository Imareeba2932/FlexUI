import click
import os
import sys
import importlib.util
from ..server.app import run_app

@click.group()
def cli():
    """FlexUI CLI Tool for running applications."""
    pass

@cli.command()
@click.argument('file_path')
def run(file_path):
    """
    Run a FlexUI application.
    
    Usage: flexui run my_app.py
    """
    if not os.path.exists(file_path):
        click.echo(f"Error: File '{file_path}' not found.")
        return

    # Add the current directory to sys.path so imports work
    sys.path.append(os.getcwd())
    
    click.echo(f"Starting FlexUI app from {file_path}...")
    
    try:
        # Load the user's python script dynamically
        spec = importlib.util.spec_from_file_location("main_app", file_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        # Once the script runs, components are registered in the Engine.
        # Now we start the Flask server to display them.
        run_app(file_path)
        
    except Exception as e:
        click.echo(f"Error running app: {e}")

if __name__ == '__main__':
    cli()
