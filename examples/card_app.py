import flexui

flexui.title("Card & Container Test")

# Test 1: Simple Card with Text and Button
with flexui.Card(title="Profile Information", color="red"):
    flexui.Text("User: John Doe", size="h2")
    flexui.Text("Status: Active", color="green")
    flexui.Button("Edit Profile", variant="primary")

# Test 2: Card with Inputs (Form inside Card)
with flexui.Card(title="Security Settings"):
    flexui.Input(label="New Password", type="password")
    flexui.Input(label="Confirm Password", type="password")
    flexui.Button("Update Settings", variant="danger")

# Small Blue Card
with flexui.Card(title="Small Warning", color="#fee2e2", width="300px", margin="0 auto"):
    flexui.Text("This is a focused alert box.", color="red", bold=True)
    flexui.Button("Accept", variant="danger")
# Big Sidebar style card
with flexui.Card(title="Navigation", width="250px", color="#f8fafc", padding="10px"):
    flexui.Button("Dashboard")
    flexui.Button("Settings")

# Test 3: Multiple Elements outside Cards
flexui.Text("End of Page", align="center")

if __name__ == "__main__":
    flexui.render()
