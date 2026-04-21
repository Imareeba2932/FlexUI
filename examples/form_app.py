import flexui

flexui.title("Form Test - FlexUI")

# Adding Typography
flexui.Text("User Registration", size="h1", bold=True)
flexui.Text("Please fill out the form below to become a member.", size="p", color="#64748b")

# Adding Inputs
flexui.Input(label="Username", placeholder="e.g. john_doe")
flexui.Input(label="Email", type="email", placeholder="john@example.com")
flexui.Input(label="Password", type="password", placeholder="Create a strong password")

# Adding Actions
flexui.Button("Register Account", variant="primary")
flexui.Button("Back to Login", variant="outline") # (Outline will use default white bg for now)

if __name__ == "__main__":
    flexui.render()
