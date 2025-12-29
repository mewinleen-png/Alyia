from flask import Flask, render_template, jsonify, request
from src.message_handler import process_user_message
import asyncio
import sys

app = Flask(__name__, template_folder='templates', static_folder='static')

# Global event loop reference
_event_loop = None

# Initialize chat history on startup based on settings
from src.settings import AUTO_CLEAR_ON_STARTUP
from src.utils.chat_history import clear_chat_history
if AUTO_CLEAR_ON_STARTUP:
    clear_chat_history()
    print("[✓] Chat history cleared on startup (AUTO_CLEAR_ON_STARTUP = True)")

def get_event_loop():
    """Get or create a persistent event loop"""
    global _event_loop
    
    try:
        # Check if we already have a loop and it's running
        if _event_loop is not None and not _event_loop.is_closed():
            return _event_loop
    except:
        pass
    
    # Create new loop
    _event_loop = asyncio.new_event_loop()
    asyncio.set_event_loop(_event_loop)
    return _event_loop

@app.route('/')
def index():
    """Serve the main chat interface"""
    return render_template('index.html')

@app.route('/api/message', methods=['POST'])
def send_message():
    """Handle incoming messages"""
    data = request.json
    user_message = data.get('message', '').strip()
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    try:
        # Get the event loop
        loop = get_event_loop()
        
        # Reset PyCharacterAI globals to ensure they're bound to current loop
        from src.core import character_ai
        character_ai.CURRENT_CLIENT = None
        character_ai.CURRENT_CHAT = None
        
        # Process the message using the loop
        response_text = loop.run_until_complete(process_user_message(user_message))
        response = {
            'status': 'success',
            'message': response_text,
            'character': 'Alyia'
        }
        return jsonify(response)
    except Exception as e:
        # Log the error for debugging
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/status', methods=['GET'])
def get_status():
    """Get current app status including mode"""
    from src.settings import CONVERSATIONAL_MODE
    return jsonify({
        'conversational_mode': CONVERSATIONAL_MODE
    }), 200

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    # Run on 0.0.0.0:5000 to be accessible from Replit preview
    app.run(host='0.0.0.0', port=5000, debug=False)
