import json
from typing import List, Dict, Any, Optional

class FlexUI:
    """
    The main core engine for FlexUI.
    
    This class acts as the central registry for all UI components.
    It maintains the order of components as they are added in the Python script
    and provides methods to export this structure for rendering.
    """
    
    _instance = None # Singleton instance
    
    def __init__(self):
        """Initialize the FlexUI engine with an empty component list."""
        self.components: List[Dict[str, Any]] = []
        self.title: str = "FlexUI App"
        # Track the nested structure (starts with root list)
        self._container_stack = [self.components]

    @classmethod
    def get_instance(cls):
        """Get or create the singleton instance of FlexUI."""
        if cls._instance is None:
            cls._instance = FlexUI()
        return cls._instance

    def add_component(self, component_type: str, props: Dict[str, Any], content: Optional[str] = None):
        """Register a new component to the active container list."""
        component_data = {
            "type": component_type,
            "props": props,
            "content": content,
            "children": [], # To hold child components if this is a container
            "id": f"{component_type}_{len(self.components)}"
        }
        # Add to whichever container is currently on top of the stack
        self._container_stack[-1].append(component_data)
        return component_data

    def push_container(self, container_list: List):
        """Enter a new container scope."""
        self._container_stack.append(container_list)

    def pop_container(self):
        """Exit the current container scope."""
        if len(self._container_stack) > 1:
            self._container_stack.pop()
        
    def set_title(self, title: str):
        """Set the page title."""
        self.title = title
        
    def to_json(self) -> str:
        """
        Export the current UI structure as a JSON string.
        This will be used by the frontend/renderer to build the HTML.
        """
        return json.dumps({
            "title": self.title,
            "components": self.components
        }, indent=4)

    def clear(self):
        """Clear all components (useful for testing or resets)."""
        self.components = []

# Create a global instance for easy access
_engine = FlexUI.get_instance()

def get_engine():
    """Public accessor for the engine instance."""
    return _engine
