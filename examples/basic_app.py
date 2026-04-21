import flexui

# 1. Set App Title using the simplified API
flexui.title("FlexUI Demo App (Installed)")

# 2. Add Text Components directly
flexui.Text("Welcome to FlexUI", size="p", align="right", color="purple")
flexui.Text("You are now running this directly using 'python basic_app.py'!", size="p", align="center")

flexui.Text("Button Variants", size="h2")
flexui.Button("Primary Button", variant="primary")
flexui.Button("Danger Button", variant="danger")
flexui.Button("Custom Purple Button", color="#8b5cf6")

# 3. Render and show the app
if __name__ == "__main__":
    flexui.render()
