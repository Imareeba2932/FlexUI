# � FlexUI Complete Library Implementation Guide


FlexUI/
├── setup.py                 # Core installation script
├── flexui/                  # Main library folder
│   ├── __init__.py          # Facade (Simple user access)
│   └── library/             # Logic implementation
│       ├── core/            # The "Brain" (Engine)
│       ├── components/      # UI Elements (Button, Text)
│       ├── server/          # Backend (Flask, Renderer)
│       └── cli/             # CLI runner
└── examples/                # Application playground
```

---

## 🛠️ 2. setup.py (Installation Logic)
**File Path:** `/setup.py`

```python
from setuptools import setup, find_packages

# Define how the library is installed
setup(
    name="flexui",               # The name of your library package
    version="0.1.0",             # Starting version
    packages=find_packages(),    # Find and include all project subfolders
    install_requires=[           # External libraries we need
        "flask", 
        "click"
    ],
    entry_points={               # Command line tool setup
        'console_scripts': [
            'flexui=flexui.library.cli.cli:cli',
        ],
    },
)
```
**⚙️ Explanation:** 
This file is the "Registry" script. It tells Python that `flexui` is a valid library. When you run `pip install -e .` in this folder, Python creates a link to your project so you can import it as a standard package globally.

---

## 🧠 3. engine.py (The Brain)
**File Path:** `/flexui/library/core/engine.py`

```python
import json
from typing import List, Dict, Any, Optional

class FlexUI:
    _instance = None # Singleton: Only one engine instance can exist

    def __init__(self):
        self.components = [] 
        self.title = "FlexUI App"
        # Track nested containers (starts with root list)
        self._container_stack = [self.components]

    def add_component(self, component_type, props, content=None):
        data = {
            "type": component_type,
            "props": props,
            "content": content,
            "children": [], # Holds nested components
            "id": f"{component_type}_{len(self.components)}"
        }
        # Add to the active container (last on the stack)
        self._container_stack[-1].append(data)
        return data

    def push_container(self, container_list):
        self._container_stack.append(container_list)

    def pop_container(self):
        if len(self._container_stack) > 1:
            self._container_stack.pop()
        
    def set_title(self, title: str):
        self.title = title

# Helper to get the single global instance easily
_engine = FlexUI.get_instance()
def get_engine():
    return _engine
```
**⚙️ Explanation:** 
This is the "Brain" or "Waiter". It manages the application state. Every time you create a Button or Text in your script, the Engine notes it down in a list. When it's time to run the app, the Engine gives this list to the Server for rendering.

---

## 🧱 4. base.py (The Component Parent)
**File Path:** `/flexui/library/components/base.py`

```python
from typing import Any, Dict, Optional
from ..core.engine import get_engine

class Component:
    """The base class for all UI components."""
    
    def __init__(self, component_type: str, content: Optional[str] = None, **props):
        self.type = component_type
        self.content = content
        self.props = props
        
        # MAGIC LINE: As soon as any component is created (initialized),
        # it calls the engine and says 'Add me to the screen list!'
        get_engine().add_component(
            component_type=self.type,
            props=self.props,
            content=self.content
        )
```
**⚙️ Explanation:** 
This is the "Parent" (Superclass). Every UI element (Button, Text) inherits from this. Instead of manually adding components to the engine in your script, we put this logic inside the `Component` constructor so it happens automatically.

---

## 🔘 5. button.py (Button Implementation)
**File Path:** `/flexui/library/components/button.py`

```python
from typing import Optional
from .base import Component

class Button(Component):
    """Modern UI Button component."""
    
    def __init__(self, label: str, variant: str = "primary", color: Optional[str] = None, **props):
        # 1. Inform the parent class that this is a 'button'
        super().__init__("button", content=label, **props)
        
        # 2. Store specific properties like variant (primary, danger)
        self.props["variant"] = variant
        
        # 3. Handle custom colors if provided
        if color:
            self.props["style_background_color"] = color
```
**⚙️ Explanation:** 
The Button class specializes the generic `Component`. It adds a `label` and a `variant` (design type). If you pass `variant="danger"`, it will eventually show up as a red button in the browser.

---

## 📜 6. text.py (Text Implementation)
**File Path:** `/flexui/library/components/text.py`

```python
from typing import Optional
from .base import Component

class Text(Component):
    """Heading and Paragraph text component."""
    
    def __init__(self, content: str, size: str = "p", color: Optional[str] = None, bold: bool = False, **props):
        # 1. Name this component 'text'
        super().__init__("text", content=content, **props)
        
        # 2. Determine the HTML tag (h1, p, etc.) based on size
        self.props["size"] = size
        self.props["tag"] = size if size in ["h1", "h2", "h3", "h4", "h5", "h6", "p"] else "p"
        
        # 3. Apply styles for design customization
        if color: self.props["style_color"] = color
        if bold: self.props["style_font_weight"] = "bold"
```
---

## ⌨️ 7. input.py (Input Implementation)
**File Path:** `/flexui/library/components/input.py`

```python
from typing import Optional
from .base import Component

class Input(Component):
    """Modern UI Input for forms."""
    
    def __init__(self, label: str, placeholder: str = "", type: str = "text", **props):
        # Name this component 'input'
        super().__init__("input", content=None, **props)
        self.props["label"] = label
        self.props["placeholder"] = placeholder
        self.props["input_type"] = type
```
**⚙️ Explanation:** 
The Input component creates a data-entry field. It handles labels (text above the box), placeholders (gray text inside), and types (like 'password' or 'email').

---

## 📦 8. card.py (The Container)
**File Path:** `/flexui/library/components/card.py`

```python
from .base import Component
from ..core.engine import get_engine

class Card(Component):
    def __init__(self, title=None, **props):
        super().__init__("card", content=None, **props)
        self.props["title"] = title

    def __enter__(self):
        # Find this card in the engine and push its 'children' list
        engine = get_engine()
        self._ref = engine._container_stack[-1][-1]
        engine.push_container(self._ref["children"])
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        get_engine().pop_container()
```
**⚙️ Explanation:** 
Cards use Python's `with` statement (Context Manager). When you enter the block, the Engine starts adding components to the Card's `children` list instead of the main page.

---

## 🎨 7. renderer.py (The Translator)
**File Path:** `/flexui/library/server/renderer.py`

```python
class HTMLRenderer:
    """Translates Python data into HTML/CSS code."""

    @staticmethod
    def render_component(component):
        # Extract data from the engine's list
        c_type = component.get("type")
        props = component.get("props", {})
        content = component.get("content", "")
        
        # Build CSS style string from 'style_' keys
        styles = []
        for key, val in props.items():
            if key.startswith("style_"):
                css_prop = key.replace("style_", "").replace("_", "-")
                styles.append(f"{css_prop}: {val}")
        style_str = "; ".join(styles)

        # HTML Conversion Logic
        if c_type == "button":
            variant = props.get("variant", "primary")
            return f'<button class="flexui-btn flexui-btn-{variant}" style="{style_str}">{content}</button>'
        
        if c_type == "text":
            tag = props.get("tag", "p")
            return f'<{tag} class="flexui-text" style="{style_str}">{content}</{tag}>'

        if c_type == "input":
            label = props.get("label", "")
            placeholder = props.get("placeholder", "")
            i_type = props.get("input_type", "text")
            return f'''
            <div class="flexui-input-wrapper" style="{style_str}">
                <label class="flexui-label">{label}</label>
                <input type="{i_type}" class="flexui-input" placeholder="{placeholder}">
            </div>
            '''
        
        return ""

    @staticmethod
    def render_page(title, components):
         # Create a full HTML document including a <style> block for pre-built themeing
         body_content = "\n".join([HTMLRenderer.render_component(c) for c in components])
         return f"<html><head><title>{title}</title><style>...</style></head><body>{body_content}</body></html>"
```
**⚙️ Explanation:** 
This is the "Chef". It takes the raw list of components (JSON) and converts it into a full HTML string. It also injects a built-in "Theme" (CSS) into the header so the components look professional immediately.

---

## 🚀 8. app.py (The Server)
**File Path:** `/flexui/library/server/app.py`

```python
from flask import Flask
from ..core.engine import get_engine
from .renderer import HTMLRenderer
import webbrowser
import threading

class FlexServer:
    """A minimal Flask server to display our UI."""
    def __init__(self):
        self.app = Flask(__name__)
        
        # Route: When user opens http://localhost:5000/
        @self.app.route('/')
        def index():
            engine = get_engine() # Get current components
            # Convert engine's data to HTML and send to browser
            return HTMLRenderer.render_page(engine.title, engine.components)

    def run(self):
        # Starts the server and opens the browser window automatically
        threading.Timer(1.2, lambda: webbrowser.open("http://localhost:5000")).start()
        self.app.run(port=5000, debug=False, use_reloader=False)

def run_app():
    FlexServer().run()
```
**⚙️ Explanation:** 
This module delivers the app to the user. It starts a Flask web server on your local machine. When you access it via a browser, it grabs the latest component list from the Engine and renders it as a page.

---

## 📦 9. FlexUI entry point
**File Path:** `/flexui/__init__.py`

```python
from .library.components.button import Button
from .library.components.text import Text
from .library.core.engine import get_engine
from .library.server.app import run_app

# Facade functions for simpler user access
def title(val): get_engine().set_title(val)
def render(): run_app()
```
**⚙️ Explanation:** 
This file allows you to write `import flexui` and access everything easily. It hides the messy folder structure inside `library/` from the end-user.

---

## 📱 10. Test App (Run with Python)
**File Path:** `/examples/basic_app.py`

```python
import flexui # Import our custom library

# 1. Setup metadata
flexui.title("Student Final Test")

# 2. Design UI (Automatically registers with Engine)
flexui.Text("Hello World!", size="h1", color="blue", bold=True)
flexui.Button("Confirm", variant="primary")
flexui.Button("Cancel", variant="danger")

# 3. Ignite the Engine and Server
if __name__ == "__main__":
    flexui.render()
```
**⚙️ Explanation:** 
This is your actual project code. You just call `flexui` functions, and a professional web interface is generated automatically.

---
🎓 **Guide Complete! Follow these steps and you will be a Python UI Master.**
