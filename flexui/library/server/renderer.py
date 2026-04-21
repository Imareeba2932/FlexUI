from typing import Dict, Any, List

class HTMLRenderer:
    """
    The Chef of our application.
    It takes the 'Order Slip' (JSON data) and cooks the 'Dish' (HTML String).
    """

    @staticmethod
    def render_component(component: Dict[str, Any]) -> str:
        """
        Converts a single component dictionary into an HTML string.
        """
        c_type = component.get("type")
        props = component.get("props", {})
        content = component.get("content", "")
        
        # 1. BUTTON RENDERER
        if c_type == "button":
            variant = props.get("variant", "primary")
            
            # Construct CSS style string from props starting with 'style_'
            custom_styles = HTMLRenderer._build_style_string(props)
            
            return f'''
            <button class="flexui-btn flexui-btn-{variant}" style="{custom_styles}">
                {content}
            </button>
            '''

        # 2. TEXT RENDERER
        elif c_type == "text":
            tag = props.get("tag", "p")
            size_class = f"flexui-text-{props.get('size', 'p')}"
            align = props.get("style_text_align", "left")
            
            custom_styles = HTMLRenderer._build_style_string(props)
            
            return f'''
            <{tag} class="flexui-text {size_class}" style="{custom_styles}">
                {content}
            </{tag}>
            '''

        # 3. INPUT RENDERER
        elif c_type == "input":
            label = props.get("label", "")
            placeholder = props.get("placeholder", "")
            i_type = props.get("input_type", "text")
            custom_styles = HTMLRenderer._build_style_string(props)
            
            return f'''
            <div class="flexui-input-wrapper" style="{custom_styles}">
                <label class="flexui-label">{label}</label>
                <input type="{i_type}" class="flexui-input" placeholder="{placeholder}">
            </div>
            '''

        # 4. CARD RENDERER (Container)
        elif c_type == "card":
            title = props.get("title", "")
            custom_styles = HTMLRenderer._build_style_string(props)
            
            # Recursively render children
            children = component.get("children", [])
            children_html = "\n".join([HTMLRenderer.render_component(child) for child in children])
            
            title_html = f'<h3 class="flexui-card-title">{title}</h3>' if title else ""
            
            return f'''
            <div class="flexui-card" style="{custom_styles}">
                {title_html}
                <div class="flexui-card-content">
                    {children_html}
                </div>
            </div>
            '''
            
        return f"<!-- Unknown Component: {c_type} -->"

    @staticmethod
    def render_page(title: str, components: List[Dict[str, Any]]) -> str:
        """
        Wraps individual components into a full HTML page.
        """
        component_html = "\n".join([HTMLRenderer.render_component(c) for c in components])
        
        return f'''
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>{title}</title>
            <style>
                /* CORE CSS RESET & VARIABLES */
                :root {{
                    --primary: #3b82f6;
                    --primary-hover: #2563eb;
                    --danger: #ef4444;
                    --danger-hover: #dc2626;
                    --gray-50: #f9fafb;
                    --gray-800: #1f2937;
                    --font-sans: 'Inter', system-ui, -apple-system, sans-serif;
                }}
                
                body {{
                    margin: 0;
                    padding: 2rem;
                    font-family: var(--font-sans);
                    background-color: var(--gray-50);
                    color: var(--gray-800);
                    max-width: 800px;
                    margin: 0 auto;
                }}
                
                /* BUTTON STYLES */
                .flexui-btn {{
                    display: inline-flex;
                    align-items: center;
                    justify-content: center;
                    padding: 0.5rem 1rem;
                    font-size: 1rem;
                    font-weight: 500;
                    border-radius: 0.375rem;
                    border: 1px solid transparent;
                    cursor: pointer;
                    transition: all 0.2s ease;
                    box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
                    margin-bottom: 1rem;
                    margin-right: 0.5rem;
                }}
                
                .flexui-btn-primary {{ background-color: var(--primary); color: white; }}
                .flexui-btn-primary:hover {{ background-color: var(--primary-hover); transform: translateY(-1px); }}
                
                .flexui-btn-danger {{ background-color: var(--danger); color: white; }}
                .flexui-btn-danger:hover {{ background-color: var(--danger-hover); transform: translateY(-1px); }}
                
                /* TEXT STYLES */
                .flexui-text-h1 {{ font-size: 2.25rem; font-weight: 800; margin-bottom: 1rem; line-height: 1.2; }}
                .flexui-text-h2 {{ font-size: 1.875rem; font-weight: 700; margin-bottom: 0.75rem; }}
                .flexui-text-p {{ font-size: 1rem; line-height: 1.6; margin-bottom: 1rem; }}

                /* INPUT STYLES */
                .flexui-input-wrapper {{ 
                    margin-bottom: 1.5rem; 
                    display: flex; 
                    flex-direction: column; 
                }}
                .flexui-label {{ 
                    font-size: 0.875rem; 
                    font-weight: 600; 
                    color: var(--text-muted); 
                    margin-bottom: 0.5rem; 
                }}
                .flexui-input {{ 
                    padding: 0.75rem 1rem; 
                    border-radius: 0.5rem; 
                    border: 1px solid var(--border-color); 
                    font-size: 1rem; 
                    transition: all 0.2s; 
                    outline: none; 
                    background: white;
                }}
                    border-color: var(--primary); 
                    box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.1); 
                }}

                /* CARD STYLES */
                .flexui-card {{
                    background: white;
                    border-radius: 12px;
                    border: 1px solid #e2e8f0;
                    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
                    padding: 0;
                    margin-bottom: 1.5rem;
                    overflow: hidden;
                }}
                .flexui-card-title {{
                    padding: 1rem 1.5rem;
                    margin: 0;
                    border-bottom: 1px solid #e2e8f0;
                    font-size: 1.125rem;
                    font-weight: 600;
                    background: #f8fafc;
                }}
                .flexui-card-content {{
                    padding: 1.5rem;
                }}
                
            </style>
        </head>
        <body>
            {component_html}
        </body>
        </html>
        '''

    @staticmethod
    def _build_style_string(props: Dict[str, Any]) -> str:
        """Helper to convert props starting with 'style_' to actual CSS string."""
        styles = []
        for key, value in props.items():
            if key.startswith("style_"):
                # "style_background_color" -> "background-color"
                css_prop = key.replace("style_", "").replace("_", "-")
                styles.append(f"{css_prop}: {value}")
        return "; ".join(styles)
