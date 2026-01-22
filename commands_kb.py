"""
Knowledge Base: Commands and their natural language descriptions
Each command has multiple variations of how users might ask for it
"""

COMMAND_KNOWLEDGE_BASE = {
    "order cancel <order_id> -soft": [
        "cancel the order",
        "cancel order with soft mode",
        "soft cancel the order",
        "cancel order softly",
        "command to cancel the order with soft cancel mode",
        "how to cancel order in soft mode",
        "soft cancellation of order",
    ],
    
    "order cancel <order_id>": [
        "cancel the order",
        "force cancel the order",
        "hard cancel the order",
        "command to force cancel the order",
        "cancel order forcefully",
        "how to cancel order",
        "command for cancelling the order",
    ],
    
    "superpool show": [
        "show superpool",
        "display superpool",
        "view superpool",
        "superpool information",
        "get superpool details",
        "how to see superpool",
        "command to show superpool",
    ],
    
    "session list": [
        "list sessions",
        "show sessions",
        "display all sessions",
        "view sessions",
        "get session list",
        "how to list sessions",
        "command to see sessions",
        "show all active sessions",
    ],
    
    "router listServices": [
        "list services",
        "show router services",
        "display services",
        "view router services",
        "get service list",
        "how to list router services",
        "command to show services",
    ],
    
    "router listEndpoints": [
        "list endpoints",
        "show router endpoints",
        "display endpoints",
        "view router endpoints",
        "get endpoint list",
        "how to list endpoints",
        "command to show endpoints",
    ],
    
    'strategy Simulation show "-<methodName>"': [
        "show simulation strategy",
        "display strategy simulation",
        "view simulation method",
        "show strategy method",
        "get simulation strategy details",
        "how to show simulation strategy",
        "command to display strategy simulation",
    ],
}


def get_all_training_data():
    """
    Flatten the knowledge base into (description, command) pairs
    Returns: List of tuples (description, command)
    """
    training_data = []
    for command, descriptions in COMMAND_KNOWLEDGE_BASE.items():
        for description in descriptions:
            training_data.append((description, command))
    return training_data
