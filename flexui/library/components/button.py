from typing import Optional
from .base import Component

class Button(Component):
    """
    Button Component for FlexUI.
    
    INTENDED HTML STRUCTURE:
    ------------------------
    <button class="flexui-btn flexui-btn-{variant}" style="{custom_styles}">
        {label}
    </button>
    
    INTENDED CSS DESIGN (Modern & Clean):
    -------------------------------------
    .flexui-btn {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        padding: 0.5rem 1rem;       /* Comfortable click area */
        font-size: 1rem;            /* Readable text */
        font-weight: 500;           /* Semi-bold for emphasis */
        border-radius: 0.375rem;    /* 6px rounded corners (Modern standard) */
        border: 1px solid transparent; 
        cursor: pointer;
        transition: all 0.2s ease;  /* Smooth hover effects */
        box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05); /* Subtle depth */
    }
    
    .flexui-btn-primary {
        background-color: #3b82f6;  /* Nice modern blue */
        color: white;
    }
    
    .flexui-btn-primary:hover {
        background-color: #2563eb;  /* Darker blue on hover */
        transform: translateY(-1px); /* Slight lift effect */
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1); /* Increased shadow */
    }
    """
    
    def __init__(
        self, 
        label: str, 
        variant: str = "primary", 
        color: Optional[str] = None,
        disabled: bool = False,
        **props
    ):
        """
        Create a Button.
        
        Args:
            label (str): The text inside the button.
            variant (str): 'primary', 'secondary', 'danger', 'outline'.
            color (str): Optional custom hex color (overrides variant).
            disabled (bool): Whether the button is disabled.
            **props: Any extra css styles or attributes.
        """
        # Store properties for the renderer
        super().__init__("button", content=label, **props)
        
        self.props["variant"] = variant
        self.props["disabled"] = disabled
        
        # If a custom color is provided, we pass it as a styleOverride
        if color:
            self.props["style_background_color"] = color
            self.props["style_border_color"] = color
            self.props["style_color"] = "white" # Assume white text for custom colors for now
