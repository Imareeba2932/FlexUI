from typing import Any, Dict, Optional
from ..core.engine import get_engine

class Component:
    """
    The Base Component Class.
    
    Every specific UI element (Button, Text, Input, etc.) will inherit from this classification.
    It automatically handles talking to the Engine (the "Waiter").
    
    When you create a component in your code, this base class ensures
    it immediately gets added to the list of things to show.
    """
    
    def __init__(self, component_type: str, content: Optional[str] = None, **props):
        """
        Initialize a new component.
        
        Args:
            component_type (str): The name of the component (e.g. 'button').
            content (Optional[str]): Text or inner content.
            **props: Any extra properties like color, size, id, keys.
        """
        self.type = component_type
        self.content = content
        self.props = props
        
        # AUTOMATIC REGISTRATION
        # This is the magic part. As soon as a component is created,
        # it calls the engine and says "Add me to the list!"
        get_engine().add_component(
            component_type=self.type,
            props=self.props,
            content=self.content
        )

    def render(self):
        # This method is a placeholder. 
        # In this specific architecture, the Python side just stores data.
        # The actual rendering happens in the HTML/JS frontend using the data we stored.
        pass
