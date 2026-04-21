from typing import Optional, Literal
from .base import Component

class Text(Component):
    """
    Text Component for headings, paragraphs, and labels.
    
    INTENDED HTML STRUCTURE:
    ------------------------
    <h1/h2/h3/p class="flexui-text flexui-text-{size}" style="{custom_styles}">
        {content}
    </h1/h2/h3/p>
    """
    
    def __init__(
        self, 
        content: str, 
        size: Literal["h1", "h2", "h3", "h4", "h5", "h6", "p", "small"] = "p", 
        color: Optional[str] = None,
        bold: bool = False,
        italic: bool = False,
        align: Literal["left", "center", "right", "justify"] = "left",
        **props
    ):
        """
        Create a Text element.
        
        Args:
            content (str): The text to display.
            size (str): Semantic size ('h1' to 'h6', 'p', 'small'). Default 'p'.
            color (str): Custom text color (hex or name).
            bold (bool): If true, makes text bold (font-weight: 600/700).
            italic (bool): If true, makes text italic.
            align (str): Text alignment.
            **props: Extra styles.
        """
        super().__init__("text", content=content, **props)
        
        self.props["size"] = size
        self.props["style_text_align"] = align
        
        # Apply strict styling
        if color:
            self.props["style_color"] = color
            
        if bold:
            self.props["style_font_weight"] = "600" if size == "p" else "700"
            
        if italic:
            self.props["style_font_style"] = "italic"
            
        # For the renderer to know which HTML tag to use (h1, p, span, etc.)
        self.props["tag"] = size if size != "small" else "span"
        if size == "small":
            self.props["style_font_size"] = "0.875rem"
            self.props["style_color"] = color or "#6b7280" # Default gray for small text
