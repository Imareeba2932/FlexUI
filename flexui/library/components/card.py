from typing import Optional
from .base import Component
from ..core.engine import get_engine

class Card(Component):
    """
    A premium Card container component.
    Use it as a context manager to group components inside it.
    
    Usage:
    with flexui.Card(title="My Details"):
        flexui.Text("Info here...")
    """
    
    def __init__(
        self, 
        title: Optional[str] = None, 
        padding: str = "20px",
        width: Optional[str] = "100%",
        height: Optional[str] = "auto",
        color: Optional[str] = "white",
        margin: str = "0 0 20px 0",
        **props
    ):
        """
        Initialize the Card.
        
        Args:
            title (str): Header text.
            padding (str): Inner padding.
            width (str): Card width (e.g., '100%', '400px').
            height (str): Card height.
            color (str): Background color (e.g., 'red', '#ff4400').
            margin (str): Outside spacing for position.
        """
        super().__init__("card", content=None, **props)
        self.props["title"] = title
        self.props["style_padding"] = padding
        self.props["style_width"] = width
        self.props["style_height"] = height
        self.props["style_background_color"] = color
        self.props["style_margin"] = margin
        self._component_ref = None

    def __enter__(self):
        """Entering the 'with' block: Push this card's children list to the stack."""
        # We need to find this component's data in the engine to get its 'children' list
        # Since super().__init__ already added it to the engine, we can reference it.
        # But for simplicity in this implementation, we can handle it via the engine directly.
        engine = get_engine()
        # The last component added was this card
        self._component_ref = engine._container_stack[-1][-1]
        engine.push_container(self._component_ref["children"])
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exiting the 'with' block: Pop the child stack."""
        get_engine().pop_container()
