"""
Chatbot Handler Module
-----------------------
Core business logic for processing user queries and generating product recommendations.
Orchestrates validation, product fetching, and response formatting.
"""

from typing import Dict, List, Optional
from validators import InputValidator
from product_service import ProductService


class RentalDesignChatbot:
    """Main chatbot handler for rental house design recommendations."""

    def __init__(self):
        """Initialize chatbot with required services."""
        self.validator = InputValidator()
        self.product_service = ProductService()

    def process_query(self, user_input: Dict) -> Dict:
        """
        Process user query and generate recommendations.

        Args:
            user_input: Dictionary containing 'budget', 'floor_plan', and 'theme'

        Returns:
            Response dictionary with recommendations or error messages
        """
        # Extract inputs with defaults
        budget = user_input.get('budget', '')
        floor_plan = user_input.get('floor_plan', '')
        theme = user_input.get('theme', '')

        # Check for missing inputs
        missing_fields = self._check_missing_fields(budget, floor_plan, theme)
        if missing_fields:
            return self._create_error_response(
                message="Missing required information",
                errors=missing_fields,
                prompts=self._generate_prompts(missing_fields)
            )

        # Validate all inputs
        is_valid, validated_data, errors = self.validator.validate_all_inputs(
            budget, floor_plan, theme
        )

        if not is_valid:
            return self._create_error_response(
                message="Invalid input provided",
                errors=errors,
                prompts=self._generate_correction_prompts(errors)
            )

        # Fetch product recommendations
        try:
            recommendations = self.product_service.fetch_products(
                budget=validated_data['budget'],
                floor_plan=validated_data['floor_plan'],
                theme=validated_data['theme']
            )

            # Format and return successful response
            return self._create_success_response(
                validated_data=validated_data,
                recommendations=recommendations
            )

        except Exception as e:
            return self._create_error_response(
                message="Error fetching product recommendations",
                errors=[f"Service error: {str(e)}"]
            )

    def _check_missing_fields(self, budget: str, floor_plan: str, theme: str) -> List[str]:
        """
        Check for missing required fields.

        Args:
            budget: Budget input
            floor_plan: Floor plan input
            theme: Theme input

        Returns:
            List of missing field names
        """
        missing = []
        if not budget or budget.strip() == '':
            missing.append('budget')
        if not floor_plan or floor_plan.strip() == '':
            missing.append('floor_plan')
        if not theme or theme.strip() == '':
            missing.append('theme')
        return missing

    def _generate_prompts(self, missing_fields: List[str]) -> Dict[str, str]:
        """
        Generate user-friendly prompts for missing fields.

        Args:
            missing_fields: List of missing field names

        Returns:
            Dictionary mapping field names to prompt messages
        """
        prompts = {}

        if 'budget' in missing_fields:
            prompts['budget'] = (
                "What is your budget for the rental house design? "
                f"(Please specify in lakhs, between {self.validator.MIN_BUDGET} "
                f"and {self.validator.MAX_BUDGET} lakhs)"
            )

        if 'floor_plan' in missing_fields:
            prompts['floor_plan'] = (
                "What floor plan style do you prefer? "
                f"Available options: {', '.join(self.validator.VALID_FLOOR_PLANS)}"
            )

        if 'theme' in missing_fields:
            prompts['theme'] = (
                "What design theme would you like? "
                f"Available options: {', '.join(self.validator.VALID_THEMES)}"
            )

        return prompts

    def _generate_correction_prompts(self, errors: List[str]) -> List[str]:
        """
        Generate helpful correction prompts based on validation errors.

        Args:
            errors: List of validation error messages

        Returns:
            List of correction prompt messages
        """
        prompts = []

        for error in errors:
            if 'budget' in error.lower():
                prompts.append(
                    f"Please provide a valid budget between {self.validator.MIN_BUDGET} "
                    f"and {self.validator.MAX_BUDGET} lakhs"
                )
            elif 'floor plan' in error.lower():
                prompts.append(
                    f"Please choose a valid floor plan: {', '.join(self.validator.VALID_FLOOR_PLANS)}"
                )
            elif 'theme' in error.lower():
                prompts.append(
                    f"Please choose a valid theme: {', '.join(self.validator.VALID_THEMES)}"
                )

        return prompts

    def _create_error_response(
        self,
        message: str,
        errors: List[str],
        prompts: Optional[Dict[str, str]] = None
    ) -> Dict:
        """
        Create standardized error response.

        Args:
            message: Main error message
            errors: List of specific errors
            prompts: Optional prompts for user guidance

        Returns:
            Error response dictionary
        """
        response = {
            'success': False,
            'message': message,
            'errors': errors
        }

        if prompts:
            response['prompts'] = prompts

        return response

    def _create_success_response(
        self,
        validated_data: Dict,
        recommendations: Dict
    ) -> Dict:
        """
        Create standardized success response with recommendations.

        Args:
            validated_data: Validated user inputs
            recommendations: Product recommendations from service

        Returns:
            Success response dictionary
        """
        # Format products for user-friendly display
        formatted_products = self._format_products(recommendations['products'])

        # Calculate budget utilization
        budget_utilization = (
            (recommendations['total_cost'] / (validated_data['budget'] * 100000)) * 100
        )

        response = {
            'success': True,
            'message': 'Here are your personalized product recommendations',
            'user_preferences': {
                'budget': f"₹{validated_data['budget']} lakhs",
                'floor_plan': validated_data['floor_plan'],
                'theme': validated_data['theme']
            },
            'recommendations': {
                'products': formatted_products,
                'total_products': recommendations['count'],
                'summary': {
                    'total_cost': f"₹{recommendations['total_cost']:,}",
                    'budget_remaining': f"₹{recommendations['budget_remaining']:,}",
                    'budget_utilization': f"{budget_utilization:.1f}%"
                }
            }
        }

        # Add helpful message if no products found
        if recommendations['count'] == 0:
            response['message'] = (
                "Unfortunately, we couldn't find products matching all your preferences within your budget. "
                "Consider adjusting your budget or exploring different themes/floor plans."
            )
            response['suggestions'] = [
                "Try increasing your budget",
                "Explore alternative design themes",
                "Consider a different floor plan style"
            ]

        return response

    def _format_products(self, products: List[Dict]) -> List[Dict]:
        """
        Format products for user-friendly display.

        Args:
            products: Raw product list

        Returns:
            Formatted product list
        """
        formatted = []

        for product in products:
            formatted.append({
                'id': product['id'],
                'name': product['name'],
                'category': product['category'].title(),
                'price': f"₹{product['price']:,}",
                'description': product['description'],
                'compatibility': {
                    'themes': product['themes'],
                    'floor_plans': product['floor_plans']
                }
            })

        return formatted

    def get_available_options(self) -> Dict:
        """
        Get all available options for themes, floor plans, and budget range.

        Returns:
            Dictionary of available options
        """
        return {
            'floor_plans': self.validator.VALID_FLOOR_PLANS,
            'themes': self.validator.VALID_THEMES,
            'budget_range': {
                'min': self.validator.MIN_BUDGET,
                'max': self.validator.MAX_BUDGET,
                'unit': 'lakhs'
            },
            'categories': self.product_service.get_categories()
        }
