from typing import Optional
from .base import Component

class Input(Component):
    """
    Electronic Input Field for forms.
    
    PREMIUM DESIGN:
    ---------------
    - border-radius: 8px (Soft look)
    - border: 1px solid #e2e8f0
    - padding: 12px
    - focus: glow-effect
    """
    
    def __init__(
        self, 
        label: str, 
        placeholder: str = "", 
        type: str = "text",
        width: Optional[str] = "100%", 
        **props
    ):
        """
        Create a Form Input Field.
        
        Args:
            label (str): Label displayed above the input.
            placeholder (str): Gray text inside the box.
            type (str): 'text', 'password', 'email', 'number'.
            width (str): CSS width e.g., '100%', '300px'.
            **props: Extra styles.
        """
        super().__init__("input", content=None, **props)
        
        self.props["label"] = label
        self.props["placeholder"] = placeholder
        self.props["input_type"] = type
        self.props["style_width"] = width
