"""
Rental House Design Chatbot Package
------------------------------------
A modular chatbot for providing personalized product recommendations
for rental property interior design.
"""

__version__ = '1.0.0'
__author__ = 'Rental Designer Team'

from .chatbot_handler import RentalDesignChatbot
from .validators import InputValidator
from .product_service import ProductService

__all__ = ['RentalDesignChatbot', 'InputValidator', 'ProductService']
