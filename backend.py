from flask import Flask, request, render_template, jsonify
from chatbot_logic import get_response  # Import your chatbot logic

app = Flask(__name__)

# Route for the main page
@app.route('/')
def index():
    return render_template('index.html')  # Renders the chatbot UI

# Route to handle chatbot messages
@app.route('/get', methods=['POST'])
def chat():
    user_message = request.json.get('message')  # Get message from frontend
    response = get_response(user_message)       # Get chatbot's reply
    return jsonify({'reply': response})         # Send response back to frontend

if __name__ == '__main__':
    app.run(debug=True)
def get_response(user_input):
    user_input = user_input.lower()

    # Keywords and canned responses
    if "schedule" in user_input:
        return "You can view your class schedule on the student portal."
    elif "library" in user_input:
        return "The library is open from 8 AM to 10 PM. Use your student ID to borrow books."
    elif "dining" in user_input or "cafeteria" in user_input:
        return "The dining hall operates from 7 AM to 8 PM. Check today's menu on the dining app."
    elif "facilities" in user_input or "gym" in user_input:
        return "Campus facilities include the gym, labs, and study rooms. Open from 6 AM to 11 PM."
    elif "admin" in user_input or "procedure" in user_input:
        return "For administrative help, visit the Registrar’s Office or the admin portal."
    else:
        return "Sorry, I didn't understand that. Try asking about schedules, dining, library, or admin services."
