"""
Test Script for Rental Design Chatbot
--------------------------------------
Simple test script to demonstrate chatbot functionality without running the server.
Useful for quick testing and development.
"""

from chatbot_handler import RentalDesignChatbot
import json


def print_separator():
    """Print a visual separator."""
    print("\n" + "="*80 + "\n")


def print_response(response):
    """Pretty print the chatbot response."""
    print(json.dumps(response, indent=2, ensure_ascii=False))


def test_successful_query():
    """Test a successful query with all valid inputs."""
    print("TEST 1: Successful Query with Valid Inputs")
    print_separator()

    chatbot = RentalDesignChatbot()

    user_input = {
        'budget': '15 lakhs',
        'floor_plan': 'compact',
        'theme': 'modern'
    }

    print("User Input:")
    print_response(user_input)
    print("\nChatbot Response:")

    response = chatbot.process_query(user_input)
    print_response(response)

    print_separator()


def test_missing_fields():
    """Test query with missing required fields."""
    print("TEST 2: Query with Missing Fields")
    print_separator()

    chatbot = RentalDesignChatbot()

    user_input = {
        'budget': '20 lakhs',
        # Missing floor_plan and theme
    }

    print("User Input:")
    print_response(user_input)
    print("\nChatbot Response:")

    response = chatbot.process_query(user_input)
    print_response(response)

    print_separator()


def test_invalid_budget():
    """Test query with invalid budget."""
    print("TEST 3: Query with Invalid Budget")
    print_separator()

    chatbot = RentalDesignChatbot()

    user_input = {
        'budget': '200 lakhs',  # Exceeds maximum
        'floor_plan': 'spacious',
        'theme': 'contemporary'
    }

    print("User Input:")
    print_response(user_input)
    print("\nChatbot Response:")

    response = chatbot.process_query(user_input)
    print_response(response)

    print_separator()


def test_invalid_theme():
    """Test query with invalid theme."""
    print("TEST 4: Query with Invalid Theme")
    print_separator()

    chatbot = RentalDesignChatbot()

    user_input = {
        'budget': '10 lakhs',
        'floor_plan': 'open-concept',
        'theme': 'futuristic'  # Invalid theme
    }

    print("User Input:")
    print_response(user_input)
    print("\nChatbot Response:")

    response = chatbot.process_query(user_input)
    print_response(response)

    print_separator()


def test_high_budget_query():
    """Test query with high budget to get more products."""
    print("TEST 5: High Budget Query")
    print_separator()

    chatbot = RentalDesignChatbot()

    user_input = {
        'budget': '50 lakhs',
        'floor_plan': 'spacious',
        'theme': 'contemporary'
    }

    print("User Input:")
    print_response(user_input)
    print("\nChatbot Response:")

    response = chatbot.process_query(user_input)
    print_response(response)

    print_separator()


def test_get_available_options():
    """Test getting available options."""
    print("TEST 6: Get Available Options")
    print_separator()

    chatbot = RentalDesignChatbot()

    print("Available Options:")
    options = chatbot.get_available_options()
    print_response(options)

    print_separator()


def test_low_budget_scenario():
    """Test with very low budget (might get no results)."""
    print("TEST 7: Low Budget Scenario")
    print_separator()

    chatbot = RentalDesignChatbot()

    user_input = {
        'budget': '2 lakhs',
        'floor_plan': 'compact',
        'theme': 'minimalist'
    }

    print("User Input:")
    print_response(user_input)
    print("\nChatbot Response:")

    response = chatbot.process_query(user_input)
    print_response(response)

    print_separator()


def main():
    """Run all tests."""
    print("\n")
    print("╔═══════════════════════════════════════════════════════════════════════════════╗")
    print("║         RENTAL HOUSE DESIGN CHATBOT - TEST SUITE                            ║")
    print("╚═══════════════════════════════════════════════════════════════════════════════╝")

    tests = [
        test_successful_query,
        test_missing_fields,
        test_invalid_budget,
        test_invalid_theme,
        test_high_budget_query,
        test_get_available_options,
        test_low_budget_scenario
    ]

    for test_func in tests:
        try:
            test_func()
        except Exception as e:
            print(f"Error in {test_func.__name__}: {str(e)}")
            print_separator()

    print("\n✅ All tests completed!")
    print("\nTo run the Flask server, execute: python app.py")
    print("Then test with: curl -X POST http://localhost:5000/api/chat -H 'Content-Type: application/json' -d '{\"budget\":\"15 lakhs\",\"floor_plan\":\"compact\",\"theme\":\"modern\"}'")
    print("\n")


if __name__ == '__main__':
    main()
