from .library.components.button import Button
from .library.components.text import Text
from .library.components.input import Input
from .library.components.card import Card
from .library.core.engine import get_engine
from .library.server.app import run_app

def title(val):
    """Set the application title."""
    get_engine().set_title(val)

def render():
    """Start the FlexUI server and show the components."""
    run_app()
