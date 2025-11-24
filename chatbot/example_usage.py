"""
Example Usage Script
--------------------
Demonstrates how to use the Rental Design Chatbot in different scenarios.
"""

from chatbot_handler import RentalDesignChatbot


def example_1_basic_usage():
    """
    Example 1: Basic usage with valid inputs
    This demonstrates the expected user flow with all correct inputs.
    """
    print("\n" + "="*80)
    print("EXAMPLE 1: Basic Usage - Modern Compact Design")
    print("="*80 + "\n")

    # Initialize the chatbot
    chatbot = RentalDesignChatbot()

    # User wants to design a rental house
    user_query = {
        'budget': '15 lakhs',
        'floor_plan': 'compact',
        'theme': 'modern'
    }

    print("User: I want to design a rental house with a modern theme and a budget")
    print("      of 15 lakhs, with a compact floor plan.\n")

    # Process the query
    response = chatbot.process_query(user_query)

    # Display results
    if response['success']:
        print(f"Bot: {response['message']}\n")
        print(f"     Based on your preferences:")
        print(f"     - Budget: {response['user_preferences']['budget']}")
        print(f"     - Floor Plan: {response['user_preferences']['floor_plan']}")
        print(f"     - Theme: {response['user_preferences']['theme']}\n")

        recommendations = response['recommendations']
        print(f"     I found {recommendations['total_products']} products for you:\n")

        # Display first 5 products
        for i, product in enumerate(recommendations['products'][:5], 1):
            print(f"     {i}. {product['name']} - {product['price']}")
            print(f"        Category: {product['category']}")
            print(f"        {product['description']}\n")

        if recommendations['total_products'] > 5:
            print(f"     ... and {recommendations['total_products'] - 5} more products\n")

        print(f"     Summary:")
        print(f"     - Total Cost: {recommendations['summary']['total_cost']}")
        print(f"     - Budget Remaining: {recommendations['summary']['budget_remaining']}")
        print(f"     - Budget Utilization: {recommendations['summary']['budget_utilization']}")


def example_2_missing_information():
    """
    Example 2: Handling missing information
    Shows how the chatbot prompts for missing data.
    """
    print("\n" + "="*80)
    print("EXAMPLE 2: Handling Missing Information")
    print("="*80 + "\n")

    chatbot = RentalDesignChatbot()

    # User provides incomplete information
    user_query = {
        'budget': '20 lakhs',
        # Missing floor_plan and theme
    }

    print("User: I have a budget of 20 lakhs for my rental property.\n")

    response = chatbot.process_query(user_query)

    if not response['success']:
        print(f"Bot: {response['message']}\n")
        print("     I need some more information:\n")

        for field, prompt in response.get('prompts', {}).items():
            print(f"     - {prompt}\n")


def example_3_high_end_design():
    """
    Example 3: High-end spacious design
    Demonstrates a higher budget scenario with different preferences.
    """
    print("\n" + "="*80)
    print("EXAMPLE 3: High-End Spacious Contemporary Design")
    print("="*80 + "\n")

    chatbot = RentalDesignChatbot()

    user_query = {
        'budget': '50 lakhs',
        'floor_plan': 'spacious',
        'theme': 'contemporary'
    }

    print("User: I want a contemporary design for a spacious layout with")
    print("      50 lakhs budget.\n")

    response = chatbot.process_query(user_query)

    if response['success']:
        recommendations = response['recommendations']
        print(f"Bot: Great! I found {recommendations['total_products']} products that")
        print(f"     match your high-end preferences.\n")
        print(f"     Total estimated cost: {recommendations['summary']['total_cost']}")
        print(f"     Budget utilization: {recommendations['summary']['budget_utilization']}\n")


def example_4_error_handling():
    """
    Example 4: Error handling with invalid inputs
    Shows how the chatbot handles validation errors.
    """
    print("\n" + "="*80)
    print("EXAMPLE 4: Error Handling - Invalid Inputs")
    print("="*80 + "\n")

    chatbot = RentalDesignChatbot()

    user_query = {
        'budget': '200 lakhs',  # Exceeds maximum
        'floor_plan': 'mega-mansion',  # Invalid
        'theme': 'futuristic'  # Invalid
    }

    print("User: I want a futuristic mega-mansion with 200 lakhs budget.\n")

    response = chatbot.process_query(user_query)

    if not response['success']:
        print(f"Bot: {response['message']}\n")
        print("     Here are the issues I found:\n")

        for error in response.get('errors', []):
            print(f"     ❌ {error}\n")

        if 'prompts' in response:
            print("     Please try again with:\n")
            for prompt in response.get('prompts', []):
                print(f"     - {prompt}\n")


def example_5_budget_conscious():
    """
    Example 5: Budget-conscious minimalist design
    Demonstrates a lower budget scenario.
    """
    print("\n" + "="*80)
    print("EXAMPLE 5: Budget-Conscious Minimalist Studio")
    print("="*80 + "\n")

    chatbot = RentalDesignChatbot()

    user_query = {
        'budget': '8 lakhs',
        'floor_plan': 'studio',
        'theme': 'minimalist'
    }

    print("User: I'm on a tight budget of 8 lakhs for a minimalist studio.\n")

    response = chatbot.process_query(user_query)

    if response['success']:
        recommendations = response['recommendations']
        print(f"Bot: Perfect! I found {recommendations['total_products']} budget-friendly")
        print(f"     products that won't compromise on style.\n")
        print(f"     You'll spend: {recommendations['summary']['total_cost']}")
        print(f"     You'll save: {recommendations['summary']['budget_remaining']}\n")


def example_6_exploring_options():
    """
    Example 6: Exploring available options
    Shows how to get all available themes, floor plans, and constraints.
    """
    print("\n" + "="*80)
    print("EXAMPLE 6: Exploring Available Options")
    print("="*80 + "\n")

    chatbot = RentalDesignChatbot()

    print("User: What options do I have for designing my rental property?\n")

    options = chatbot.get_available_options()

    print("Bot: Here are all the options available:\n")

    print("     📐 Floor Plans:")
    for fp in options['floor_plans']:
        print(f"        - {fp}")

    print("\n     🎨 Design Themes:")
    for theme in options['themes']:
        print(f"        - {theme}")

    print(f"\n     💰 Budget Range:")
    print(f"        - Minimum: {options['budget_range']['min']} {options['budget_range']['unit']}")
    print(f"        - Maximum: {options['budget_range']['max']} {options['budget_range']['unit']}")

    print(f"\n     📦 Product Categories:")
    for category in options['categories']:
        print(f"        - {category}")


def main():
    """Run all examples."""
    print("\n")
    print("╔═══════════════════════════════════════════════════════════════════════════════╗")
    print("║       RENTAL HOUSE DESIGN CHATBOT - USAGE EXAMPLES                          ║")
    print("╚═══════════════════════════════════════════════════════════════════════════════╝")

    examples = [
        example_1_basic_usage,
        example_2_missing_information,
        example_3_high_end_design,
        example_4_error_handling,
        example_5_budget_conscious,
        example_6_exploring_options
    ]

    for example_func in examples:
        try:
            example_func()
        except Exception as e:
            print(f"\nError in {example_func.__name__}: {str(e)}\n")

    print("\n" + "="*80)
    print("\n✅ All examples completed!\n")
    print("To start the web server, run: python app.py")
    print("Then access the API at: http://localhost:5000\n")


if __name__ == '__main__':
    main()
