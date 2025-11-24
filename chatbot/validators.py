"""
Input Validation Module
-----------------------
Handles validation and sanitization of user inputs for the rental house design chatbot.
Validates budget, floor plan styles, and design themes.
"""

from typing import Dict, List, Tuple, Optional
import re


class InputValidator:
    """Validates and sanitizes user inputs for the chatbot."""

    # Supported floor plan styles
    VALID_FLOOR_PLANS = [
        'compact', 'spacious', 'open-concept', 'traditional',
        'studio', 'duplex', 'triplex'
    ]

    # Supported design themes
    VALID_THEMES = [
        'modern', 'contemporary', 'minimalist', 'industrial',
        'scandinavian', 'traditional', 'rustic', 'bohemian',
        'mid-century', 'coastal'
    ]

    # Budget constraints (in lakhs)
    MIN_BUDGET = 1
    MAX_BUDGET = 100

    @staticmethod
    def validate_budget(budget_input: str) -> Tuple[bool, Optional[float], Optional[str]]:
        """
        Validate budget input.

        Args:
            budget_input: User's budget input as string

        Returns:
            Tuple of (is_valid, budget_value, error_message)
        """
        try:
            # Remove common text patterns like "lakhs", "lakh", etc.
            cleaned = re.sub(r'(lakhs?|inr|rs\.?|rupees?)', '', budget_input.lower(), flags=re.IGNORECASE)
            cleaned = cleaned.strip()

            # Extract numeric value
            budget = float(cleaned)

            # Validate range
            if budget < InputValidator.MIN_BUDGET:
                return False, None, f"Budget must be at least {InputValidator.MIN_BUDGET} lakh"

            if budget > InputValidator.MAX_BUDGET:
                return False, None, f"Budget cannot exceed {InputValidator.MAX_BUDGET} lakhs"

            return True, budget, None

        except ValueError:
            return False, None, "Please provide a valid numeric budget (e.g., '15 lakhs' or '15')"

    @staticmethod
    def validate_floor_plan(floor_plan_input: str) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Validate floor plan style input.

        Args:
            floor_plan_input: User's floor plan style preference

        Returns:
            Tuple of (is_valid, normalized_value, error_message)
        """
        normalized = floor_plan_input.lower().strip()

        # Check for exact match
        if normalized in InputValidator.VALID_FLOOR_PLANS:
            return True, normalized, None

        # Check for partial matches
        matches = [fp for fp in InputValidator.VALID_FLOOR_PLANS if normalized in fp or fp in normalized]
        if matches:
            return True, matches[0], None

        return False, None, f"Invalid floor plan. Choose from: {', '.join(InputValidator.VALID_FLOOR_PLANS)}"

    @staticmethod
    def validate_theme(theme_input: str) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Validate design theme input.

        Args:
            theme_input: User's design theme preference

        Returns:
            Tuple of (is_valid, normalized_value, error_message)
        """
        normalized = theme_input.lower().strip()

        # Check for exact match
        if normalized in InputValidator.VALID_THEMES:
            return True, normalized, None

        # Check for partial matches
        matches = [theme for theme in InputValidator.VALID_THEMES if normalized in theme or theme in normalized]
        if matches:
            return True, matches[0], None

        return False, None, f"Invalid theme. Choose from: {', '.join(InputValidator.VALID_THEMES)}"

    @staticmethod
    def validate_all_inputs(budget: str, floor_plan: str, theme: str) -> Tuple[bool, Dict, List[str]]:
        """
        Validate all user inputs at once.

        Args:
            budget: Budget input string
            floor_plan: Floor plan style input
            theme: Design theme input

        Returns:
            Tuple of (is_valid, validated_data, error_messages)
        """
        errors = []
        validated_data = {}

        # Validate budget
        is_valid, budget_value, error = InputValidator.validate_budget(budget)
        if is_valid:
            validated_data['budget'] = budget_value
        else:
            errors.append(error)

        # Validate floor plan
        is_valid, floor_plan_value, error = InputValidator.validate_floor_plan(floor_plan)
        if is_valid:
            validated_data['floor_plan'] = floor_plan_value
        else:
            errors.append(error)

        # Validate theme
        is_valid, theme_value, error = InputValidator.validate_theme(theme)
        if is_valid:
            validated_data['theme'] = theme_value
        else:
            errors.append(error)

        return len(errors) == 0, validated_data, errors
