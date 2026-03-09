# Simple Reflex Agent for Vacuum Cleaner World

def reflex_vacuum_agent(location, status):
    if status == "Dirty":
        return "Suck"
    elif location == "A":
        return "Right"
    elif location == "B":
        return "Left"

# Test the agent
location = "A"
status = "Dirty"

action = reflex_vacuum_agent(location, status)
print("Location:", location, "Status:", status, "Action:", action)