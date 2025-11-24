"""
Flask Application - Rental House Design Chatbot
------------------------------------------------
Main application file with API endpoints for the chatbot.
Provides REST API for processing user queries and getting recommendations.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from chatbot_handler import RentalDesignChatbot
import logging

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for cross-origin requests (useful for frontend integration)
CORS(app)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize chatbot
chatbot = RentalDesignChatbot()


@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint to verify service status.

    Returns:
        JSON response with service status
    """
    return jsonify({
        'status': 'healthy',
        'service': 'rental-design-chatbot',
        'version': '1.0.0'
    }), 200


@app.route('/api/chat', methods=['POST'])
def process_chat():
    """
    Main chatbot endpoint for processing user queries.

    Expected JSON payload:
    {
        "budget": "15 lakhs",
        "floor_plan": "compact",
        "theme": "modern"
    }

    Returns:
        JSON response with product recommendations or error messages
    """
    try:
        # Get JSON data from request
        user_input = request.get_json()

        if not user_input:
            return jsonify({
                'success': False,
                'message': 'No input provided',
                'error': 'Request body must contain JSON data'
            }), 400

        # Log the request
        logger.info(f"Processing chat request: {user_input}")

        # Process the query through chatbot
        response = chatbot.process_query(user_input)

        # Determine HTTP status code based on success
        status_code = 200 if response.get('success', False) else 400

        # Log the response
        logger.info(f"Chat response: success={response.get('success')}, "
                   f"products={response.get('recommendations', {}).get('total_products', 0)}")

        return jsonify(response), status_code

    except Exception as e:
        logger.error(f"Error processing chat request: {str(e)}", exc_info=True)
        return jsonify({
            'success': False,
            'message': 'Internal server error',
            'error': str(e)
        }), 500


@app.route('/api/options', methods=['GET'])
def get_options():
    """
    Get available options for themes, floor plans, and budget constraints.

    Returns:
        JSON response with all available options
    """
    try:
        options = chatbot.get_available_options()
        return jsonify({
            'success': True,
            'options': options
        }), 200

    except Exception as e:
        logger.error(f"Error fetching options: {str(e)}", exc_info=True)
        return jsonify({
            'success': False,
            'message': 'Error fetching options',
            'error': str(e)
        }), 500


@app.route('/api/natural-language', methods=['POST'])
def process_natural_language():
    """
    Process natural language input (future enhancement).

    This endpoint can be extended to parse free-form text like:
    "I want to design a rental house with a modern theme and a budget of 15 lakhs,
    with a compact floor plan."

    Expected JSON payload:
    {
        "message": "I want a modern design with 15 lakhs budget..."
    }

    Returns:
        JSON response with parsed inputs or recommendations
    """
    try:
        data = request.get_json()
        message = data.get('message', '')

        if not message:
            return jsonify({
                'success': False,
                'message': 'No message provided'
            }), 400

        # TODO: Implement NLP parsing logic here
        # For now, return a helpful message
        return jsonify({
            'success': False,
            'message': 'Natural language processing is not yet implemented',
            'suggestion': 'Please use the /api/chat endpoint with structured data',
            'example': {
                'budget': '15 lakhs',
                'floor_plan': 'compact',
                'theme': 'modern'
            }
        }), 501

    except Exception as e:
        logger.error(f"Error processing natural language: {str(e)}", exc_info=True)
        return jsonify({
            'success': False,
            'message': 'Internal server error',
            'error': str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        'success': False,
        'message': 'Endpoint not found',
        'error': 'The requested URL was not found on the server'
    }), 404


@app.errorhandler(405)
def method_not_allowed(error):
    """Handle 405 errors."""
    return jsonify({
        'success': False,
        'message': 'Method not allowed',
        'error': 'The method is not allowed for the requested URL'
    }), 405


if __name__ == '__main__':
    # Run the Flask development server
    # In production, use a proper WSGI server like Gunicorn or uWSGI
    logger.info("Starting Rental Design Chatbot API server...")
    app.run(
        host='0.0.0.0',  # Listen on all network interfaces
        port=5000,       # Default Flask port
        debug=True       # Enable debug mode (disable in production)
    )
