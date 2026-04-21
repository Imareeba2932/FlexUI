from flask import Flask
from ..core.engine import get_engine
from .renderer import HTMLRenderer
import threading
import webbrowser
import time
import os

class FlexServer:
    """
    A lightweight internal web server using Flask.
    It takes the components registered in the Engine and serves them as a webpage.
    """
    
    def __init__(self):
        self.app = Flask(__name__)
        self.configure_routes()
        
    def configure_routes(self):
        """Define the URL routes for the web server."""
        
        @self.app.route('/')
        def index():
            # 1. Get the latest list of components from the Engine
            engine = get_engine()
            components = engine.components
            title = engine.title
            
            # 2. Convert them to HTML using our Renderer
            html_content = HTMLRenderer.render_page(title, components)
            
            # 3. Send the HTML to the browser
            return html_content

    def run(self, host='localhost', port=5000):
        """
        Start the web server and open the browser.
        """
        # Only open browser once (not on reloader restarts)
        if not os.environ.get('WERKZEUG_RUN_MAIN'):
            import logging
            log = logging.getLogger('werkzeug')
            log.setLevel(logging.ERROR)
            print(f"🚀 FlexUI Dev Server starting at http://{host}:{port}")
            threading.Timer(1.5, lambda: webbrowser.open(f"http://{host}:{port}")).start()
        
        # Run with Reloader enabled for Hot-Reloading
        self.app.run(
            host=host, 
            port=port, 
            debug=True, 
            use_reloader=True, 
            threaded=True
        )

# Singleton instance
_server = FlexServer()

def run_app(file_path: str = None):
    """
    Public function to start the app.
    Args:
        file_path (str): The python file path (used for auto-reload future features).
    """
    _server.run()
