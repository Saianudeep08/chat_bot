# app.py

from flask import Flask, request, jsonify
# The following lines are not necessary for Gemini but will not cause an error
from nltk.stem import WordNetLemmatizer
import nltk
import json

# Import the necessary libraries for Gemini and environment variables
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv() 

# Configure the Gemini API with the key from the environment variable
genai.configure(api_key=os.environ["GEMINI_API_KEY"])

# Initialize Flask app
app = Flask(__name__)

# The rest of your code to load intents and classify sentences is no longer needed
# because the Gemini API will handle the conversational logic.
# You can remove these lines for a cleaner, Gemini-only bot.

# def classify_sentence(sentence):
#    # ... (remove this function)
#
# with open('intents.json', 'r') as file:
#    intents = json.load(file)
#
# lemmatizer = WordNetLemmatizer()


@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    print(f"User message received: {user_message}")

    try:
        # Create a Gemini model instance
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Get a response from the Gemini API
        response = model.generate_content(user_message)
        
        # Extract the text from the response
        bot_response = response.text
    except Exception as e:
        # Handle any errors from the API call
        bot_response = f"An error occurred: {e}"
        print(f"Gemini API error: {e}")

    return jsonify({"response": bot_response})

if __name__ == '__main__':
    from flask_cors import CORS
    CORS(app)
    app.run(debug=True)