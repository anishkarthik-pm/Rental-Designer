"""
Product Catalogue Service Module
---------------------------------
Handles interaction with product catalogue API (mock implementation).
In production, this would connect to a real e-commerce API.
"""

from typing import List, Dict, Optional
import random


class ProductService:
    """Service for fetching and filtering products from catalogue."""

    def __init__(self):
        """Initialize the product service with mock data."""
        self.mock_products = self._generate_mock_catalogue()

    def _generate_mock_catalogue(self) -> List[Dict]:
        """
        Generate mock product catalogue.

        In production, this would be replaced with actual API calls.

        Returns:
            List of product dictionaries
        """
        products = [
            # Furniture
            {
                'id': 'PROD001',
                'name': 'Modern Sofa Set',
                'category': 'furniture',
                'price': 45000,
                'themes': ['modern', 'contemporary', 'minimalist'],
                'floor_plans': ['compact', 'spacious', 'open-concept'],
                'description': '3-seater sofa with clean lines and neutral upholstery'
            },
            {
                'id': 'PROD002',
                'name': 'Compact Dining Table',
                'category': 'furniture',
                'price': 18000,
                'themes': ['modern', 'minimalist', 'scandinavian'],
                'floor_plans': ['compact', 'studio'],
                'description': 'Space-saving 4-seater dining table'
            },
            {
                'id': 'PROD003',
                'name': 'King Size Bed Frame',
                'category': 'furniture',
                'price': 35000,
                'themes': ['contemporary', 'traditional', 'modern'],
                'floor_plans': ['spacious', 'traditional', 'duplex'],
                'description': 'Elegant wooden bed frame with storage'
            },
            {
                'id': 'PROD004',
                'name': 'Minimalist Wardrobe',
                'category': 'furniture',
                'price': 28000,
                'themes': ['minimalist', 'modern', 'scandinavian'],
                'floor_plans': ['compact', 'studio', 'spacious'],
                'description': '2-door wardrobe with mirror finish'
            },

            # Lighting
            {
                'id': 'PROD005',
                'name': 'Industrial Pendant Lights',
                'category': 'lighting',
                'price': 8500,
                'themes': ['industrial', 'modern', 'contemporary'],
                'floor_plans': ['open-concept', 'spacious', 'duplex'],
                'description': 'Set of 3 metal pendant lights'
            },
            {
                'id': 'PROD006',
                'name': 'LED Strip Lighting Kit',
                'category': 'lighting',
                'price': 3500,
                'themes': ['modern', 'contemporary', 'minimalist'],
                'floor_plans': ['compact', 'studio', 'open-concept'],
                'description': 'Smart LED strips for ambient lighting'
            },
            {
                'id': 'PROD007',
                'name': 'Scandinavian Floor Lamp',
                'category': 'lighting',
                'price': 6500,
                'themes': ['scandinavian', 'minimalist', 'modern'],
                'floor_plans': ['compact', 'spacious', 'studio'],
                'description': 'Wooden tripod floor lamp with fabric shade'
            },

            # Decor
            {
                'id': 'PROD008',
                'name': 'Abstract Wall Art Set',
                'category': 'decor',
                'price': 5500,
                'themes': ['modern', 'contemporary', 'minimalist'],
                'floor_plans': ['compact', 'spacious', 'open-concept'],
                'description': 'Set of 3 framed abstract prints'
            },
            {
                'id': 'PROD009',
                'name': 'Bohemian Throw Pillows',
                'category': 'decor',
                'price': 2500,
                'themes': ['bohemian', 'coastal', 'rustic'],
                'floor_plans': ['compact', 'studio', 'traditional'],
                'description': 'Set of 4 colorful patterned cushions'
            },
            {
                'id': 'PROD010',
                'name': 'Indoor Plant Collection',
                'category': 'decor',
                'price': 4500,
                'themes': ['modern', 'scandinavian', 'bohemian', 'coastal'],
                'floor_plans': ['compact', 'spacious', 'open-concept'],
                'description': '5 low-maintenance plants with planters'
            },

            # Kitchen & Appliances
            {
                'id': 'PROD011',
                'name': 'Modular Kitchen Cabinets',
                'category': 'kitchen',
                'price': 85000,
                'themes': ['modern', 'contemporary', 'minimalist'],
                'floor_plans': ['compact', 'open-concept', 'spacious'],
                'description': 'Complete modular kitchen setup for 8x10 space'
            },
            {
                'id': 'PROD012',
                'name': 'Compact Kitchen Appliance Set',
                'category': 'kitchen',
                'price': 25000,
                'themes': ['modern', 'minimalist', 'contemporary'],
                'floor_plans': ['compact', 'studio'],
                'description': 'Microwave, toaster, and kettle set'
            },

            # Storage Solutions
            {
                'id': 'PROD013',
                'name': 'Wall-Mounted Shelving Unit',
                'category': 'storage',
                'price': 7500,
                'themes': ['industrial', 'minimalist', 'modern'],
                'floor_plans': ['compact', 'studio', 'open-concept'],
                'description': 'Space-saving floating shelves'
            },
            {
                'id': 'PROD014',
                'name': 'Multifunctional Storage Ottoman',
                'category': 'storage',
                'price': 5500,
                'themes': ['modern', 'contemporary', 'minimalist'],
                'floor_plans': ['compact', 'studio'],
                'description': 'Ottoman with hidden storage compartment'
            },

            # Flooring & Rugs
            {
                'id': 'PROD015',
                'name': 'Modern Area Rug',
                'category': 'flooring',
                'price': 12000,
                'themes': ['modern', 'contemporary', 'scandinavian'],
                'floor_plans': ['spacious', 'open-concept', 'duplex'],
                'description': '6x9 feet geometric pattern rug'
            },
            {
                'id': 'PROD016',
                'name': 'Vinyl Flooring Planks',
                'category': 'flooring',
                'price': 45000,
                'themes': ['modern', 'industrial', 'contemporary'],
                'floor_plans': ['compact', 'spacious', 'studio'],
                'description': 'Water-resistant vinyl flooring for 500 sq ft'
            },

            # Bathroom
            {
                'id': 'PROD017',
                'name': 'Modern Bathroom Vanity',
                'category': 'bathroom',
                'price': 22000,
                'themes': ['modern', 'contemporary', 'minimalist'],
                'floor_plans': ['compact', 'spacious', 'duplex'],
                'description': 'Wall-mounted vanity with mirror cabinet'
            },
            {
                'id': 'PROD018',
                'name': 'Shower Enclosure Kit',
                'category': 'bathroom',
                'price': 18000,
                'themes': ['modern', 'contemporary'],
                'floor_plans': ['compact', 'studio', 'spacious'],
                'description': 'Glass shower enclosure with fixtures'
            }
        ]

        return products

    def fetch_products(self, budget: float, floor_plan: str, theme: str) -> Dict:
        """
        Fetch products from catalogue based on user preferences.

        This is a MOCK implementation. In production, replace with:
        - API endpoint: GET https://api.example.com/products
        - Query parameters: budget, floor_plan, theme
        - Authentication headers
        - Error handling for API failures

        Args:
            budget: Maximum budget in lakhs
            floor_plan: Floor plan style preference
            theme: Design theme preference

        Returns:
            Dictionary containing filtered products and metadata
        """
        # Convert budget from lakhs to rupees
        budget_in_rupees = budget * 100000

        # Filter products based on criteria
        filtered_products = []

        for product in self.mock_products:
            # Check if product matches theme and floor plan
            theme_match = theme in product['themes']
            floor_plan_match = floor_plan in product['floor_plans']
            within_budget = product['price'] <= budget_in_rupees

            if theme_match and floor_plan_match and within_budget:
                filtered_products.append(product)

        # Sort by price (ascending)
        filtered_products.sort(key=lambda x: x['price'])

        # Calculate total cost of all recommendations
        total_cost = sum(p['price'] for p in filtered_products)

        return {
            'products': filtered_products,
            'count': len(filtered_products),
            'total_cost': total_cost,
            'budget_remaining': budget_in_rupees - total_cost,
            'currency': 'INR'
        }

    def get_product_by_id(self, product_id: str) -> Optional[Dict]:
        """
        Fetch a specific product by ID.

        Args:
            product_id: Unique product identifier

        Returns:
            Product dictionary or None if not found
        """
        for product in self.mock_products:
            if product['id'] == product_id:
                return product
        return None

    def get_categories(self) -> List[str]:
        """
        Get all available product categories.

        Returns:
            List of category names
        """
        categories = set(product['category'] for product in self.mock_products)
        return sorted(list(categories))
