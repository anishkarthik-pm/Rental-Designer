# Rental House Design Chatbot

A modular chatbot backend for providing personalized product recommendations for rental property design. Built with Flask, featuring input validation, mock product catalogue integration, and extensible architecture.

## Features

- ✅ **Input Validation**: Robust validation for budget, floor plan styles, and design themes
- ✅ **Product Recommendations**: Curated suggestions based on user preferences
- ✅ **Budget Tracking**: Real-time budget utilization and remaining balance
- ✅ **Mock API**: Ready-to-replace mock product catalogue for testing
- ✅ **RESTful API**: Clean REST endpoints for easy frontend integration
- ✅ **Error Handling**: User-friendly error messages and prompts
- ✅ **Modular Design**: Separated concerns for easy maintenance and testing

## Project Structure

```
chatbot/
├── app.py                 # Main Flask application with API routes
├── chatbot_handler.py     # Core chatbot logic and orchestration
├── validators.py          # Input validation module
├── product_service.py     # Mock product catalogue API service
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Setup Steps

1. **Clone or navigate to the project directory**:
   ```bash
   cd /path/to/Rental-Designer/chatbot
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment**:
   - On Linux/Mac:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### Development Server

Start the Flask development server:

```bash
python app.py
```

The server will start on `http://localhost:5000`

### Production Deployment

For production, use a WSGI server like Gunicorn:

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## API Endpoints

### 1. Health Check

**GET** `/health`

Check if the service is running.

**Response:**
```json
{
  "status": "healthy",
  "service": "rental-design-chatbot",
  "version": "1.0.0"
}
```

### 2. Get Available Options

**GET** `/api/options`

Get all available floor plans, themes, and budget constraints.

**Response:**
```json
{
  "success": true,
  "options": {
    "floor_plans": ["compact", "spacious", "open-concept", ...],
    "themes": ["modern", "contemporary", "minimalist", ...],
    "budget_range": {
      "min": 1,
      "max": 100,
      "unit": "lakhs"
    }
  }
}
```

### 3. Process Chat Query

**POST** `/api/chat`

Main endpoint for getting product recommendations.

**Request Body:**
```json
{
  "budget": "15 lakhs",
  "floor_plan": "compact",
  "theme": "modern"
}
```

**Success Response:**
```json
{
  "success": true,
  "message": "Here are your personalized product recommendations",
  "user_preferences": {
    "budget": "₹15 lakhs",
    "floor_plan": "compact",
    "theme": "modern"
  },
  "recommendations": {
    "products": [
      {
        "id": "PROD001",
        "name": "Modern Sofa Set",
        "category": "Furniture",
        "price": "₹45,000",
        "description": "3-seater sofa with clean lines",
        "compatibility": {
          "themes": ["modern", "contemporary"],
          "floor_plans": ["compact", "spacious"]
        }
      }
    ],
    "total_products": 12,
    "summary": {
      "total_cost": "₹2,45,000",
      "budget_remaining": "₹12,55,000",
      "budget_utilization": "16.3%"
    }
  }
}
```

**Error Response (Missing Fields):**
```json
{
  "success": false,
  "message": "Missing required information",
  "errors": ["budget", "theme"],
  "prompts": {
    "budget": "What is your budget for the rental house design?",
    "theme": "What design theme would you like?"
  }
}
```

## Example Usage

### Using cURL

```bash
# Get available options
curl http://localhost:5000/api/options

# Get recommendations
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "budget": "15 lakhs",
    "floor_plan": "compact",
    "theme": "modern"
  }'
```

### Using Python Requests

```python
import requests

# API endpoint
url = "http://localhost:5000/api/chat"

# User preferences
payload = {
    "budget": "15 lakhs",
    "floor_plan": "compact",
    "theme": "modern"
}

# Make request
response = requests.post(url, json=payload)
data = response.json()

# Display recommendations
if data['success']:
    print(f"Found {data['recommendations']['total_products']} products:")
    for product in data['recommendations']['products']:
        print(f"- {product['name']}: {product['price']}")
else:
    print(f"Error: {data['message']}")
```

### Using JavaScript (Fetch API)

```javascript
fetch('http://localhost:5000/api/chat', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    budget: '15 lakhs',
    floor_plan: 'compact',
    theme: 'modern'
  })
})
.then(response => response.json())
.then(data => {
  if (data.success) {
    console.log('Recommendations:', data.recommendations);
  } else {
    console.error('Error:', data.message);
  }
});
```

## Supported Options

### Floor Plan Styles
- `compact` - Space-efficient layouts
- `spacious` - Open, large layouts
- `open-concept` - Unified living spaces
- `traditional` - Separate rooms
- `studio` - Single room design
- `duplex` - Two-floor layout
- `triplex` - Three-floor layout

### Design Themes
- `modern` - Contemporary clean lines
- `contemporary` - Current trends
- `minimalist` - Simple, uncluttered
- `industrial` - Raw, urban aesthetic
- `scandinavian` - Nordic simplicity
- `traditional` - Classic styling
- `rustic` - Natural, countryside
- `bohemian` - Eclectic, artistic
- `mid-century` - 1950s-60s retro
- `coastal` - Beach-inspired

### Budget Range
- **Minimum**: 1 lakh
- **Maximum**: 100 lakhs
- **Currency**: Indian Rupees (INR)

## Extending to Real API

To integrate with a real e-commerce API, modify `product_service.py`:

```python
import requests

class ProductService:
    def __init__(self, api_url, api_key):
        self.api_url = api_url
        self.api_key = api_key

    def fetch_products(self, budget, floor_plan, theme):
        # Replace mock implementation with actual API call
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }

        params = {
            'budget': budget * 100000,
            'floor_plan': floor_plan,
            'theme': theme
        }

        response = requests.get(
            f'{self.api_url}/products',
            headers=headers,
            params=params
        )

        return response.json()
```

## Future Enhancements

- [ ] Natural language processing for free-form queries
- [ ] User session management and history
- [ ] Product comparison feature
- [ ] Save/export recommendations
- [ ] Integration with real e-commerce APIs
- [ ] Image-based product browsing
- [ ] Room-by-room recommendations
- [ ] Cost estimation calculator
- [ ] 3D visualization integration

## Error Handling

The chatbot provides detailed error messages and helpful prompts:

- **Missing inputs**: Prompts for required information
- **Invalid budget**: Range validation with helpful messages
- **Invalid theme/floor plan**: Suggestions for valid options
- **No products found**: Alternative suggestions
- **API errors**: Graceful degradation with error messages

## Testing

To test the chatbot manually:

1. Start the server: `python app.py`
2. Use cURL, Postman, or the examples above
3. Try different combinations of inputs
4. Test error scenarios (invalid budget, missing fields, etc.)

## License

This project is part of the Rental-Designer application.

## Support

For issues or questions, please refer to the main project repository.
