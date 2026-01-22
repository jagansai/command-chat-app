"""
Test script to demonstrate the command matcher capabilities
"""

from command_matcher import CommandMatcher


def test_queries():
    """
    Test various queries to see how well the matcher performs
    """
    print("=" * 70)
    print("  TESTING COMMAND MATCHER")
    print("=" * 70)
    print()
    
    matcher = CommandMatcher(confidence_threshold=0.2)
    
    # Test queries from user's examples
    test_cases = [
        "command to cancel the order",
        "command cancelling the order",
        "command to cancel the order with soft cancel mode",
        "command to force cancel the order",
        "show me superpool",
        "how do I list sessions",
        "display router services",
        "what are the endpoints",
        "simulation strategy",
        # Additional edge cases
        "cancel order soft",
        "soft cancel",
        "force cancel",
        "session",
        "router",
    ]
    
    print("Running test queries:\n")
    
    for query in test_cases:
        print(f"Query: '{query}'")
        result = matcher.find_command(query)
        
        if result:
            print(f"  ✓ {result['command']}")
            print(f"    Confidence: {result['confidence']:.2%}")
        else:
            print("  ✗ No match found")
        print()


if __name__ == "__main__":
    test_queries()
