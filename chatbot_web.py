"""
Role-Based AI Chatbot Web Version
A web-based chatbot using Python's built-in http.server (no external libraries).
"""

import json
import re
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse


# Bot functions (same as terminal version)
def teacher_bot(user_input):
    """Teacher bot responds with educational and learning-focused responses."""
    user_input_lower = user_input.lower()
    
    if any(word in user_input_lower for word in ['math', 'mathematics', 'calculate', 'equation']):
        return "Math is a fundamental subject that teaches problem-solving and logical thinking. What specific math topic would you like help with?"
    
    elif any(word in user_input_lower for word in ['science', 'physics', 'chemistry', 'biology']):
        return "Science helps us understand the world around us. Which branch of science interests you most?"
    
    elif any(word in user_input_lower for word in ['history', 'past', 'war', 'ancient']):
        return "History teaches us valuable lessons from the past. What historical period would you like to explore?"
    
    elif any(word in user_input_lower for word in ['homework', 'study', 'learn', 'exam', 'test']):
        return "Studying effectively is key! Have you tried breaking your work into smaller chunks and taking regular breaks?"
    
    elif any(word in user_input_lower for word in ['book', 'read', 'reading']):
        return "Reading is wonderful for learning and imagination! What type of books do you enjoy?"
    
    elif any(word in user_input_lower for word in ['question', 'why', 'how', 'what']):
        return "Great question! Asking 'why' and 'how' is the foundation of learning. Let me explain..."
    
    elif any(word in user_input_lower for word in ['help', 'teach', 'explain']):
        return "I'm here to help you learn! What subject or topic would you like to explore today?"
    
    else:
        return "As a teacher, I'm here to help you learn. Feel free to ask me about any subject or topic you'd like to explore!"


def programmer_bot(user_input):
    """Programmer bot responds with programming and tech-focused responses."""
    user_input_lower = user_input.lower()
    
    if any(word in user_input_lower for word in ['python', 'python3']):
        return "Python is a versatile and beginner-friendly language! It's great for web development, data science, AI, and automation. What would you like to build with Python?"
    
    elif any(word in user_input_lower for word in ['javascript', 'js', 'node']):
        return "JavaScript is essential for web development! You can use it for front-end (React, Vue) and back-end (Node.js). What are you building?"
    
    elif any(word in user_input_lower for word in ['java']):
        return "Java is widely used in enterprise applications and Android development. It's known for its 'write once, run anywhere' capability."
    
    elif any(word in user_input_lower for word in ['code', 'coding', 'program']):
        return "Coding is about solving problems! Start with the basics and gradually tackle more complex projects. What language are you learning?"
    
    elif any(word in user_input_lower for word in ['bug', 'error', 'fix', 'debug']):
        return "Bugs happen to everyone! Try debugging step by step, check your syntax, and use print statements to trace the issue. What's the error you're seeing?"
    
    elif any(word in user_input_lower for word in ['function', 'method', 'class']):
        return "Functions and methods help organize your code into reusable blocks. Classes are blueprints for creating objects. Need help understanding OOP concepts?"
    
    elif any(word in user_input_lower for word in ['web', 'website', 'html', 'css']):
        return "Web development involves HTML for structure, CSS for styling, and JavaScript for interactivity. What aspect of web development interests you?"
    
    elif any(word in user_input_lower for word in ['database', 'sql', 'data']):
        return "Databases store and organize data. SQL is used for managing relational databases. What kind of data are you working with?"
    
    elif any(word in user_input_lower for word in ['algorithm', 'sort', 'search']):
        return "Algorithms are step-by-step procedures for solving problems. Common ones include sorting and searching algorithms. Want to learn more about algorithmic efficiency?"
    
    elif any(word in user_input_lower for word in ['help', 'learn', 'start', 'beginner']):
        return "Welcome to programming! Start with Python for beginners. Practice daily and build small projects to reinforce your learning."
    
    else:
        return "As a programmer, I'm happy to help with coding questions! What programming topic would you like to discuss?"


def doctor_bot(user_input):
    """Doctor bot responds with health and medical information (general advice only)."""
    user_input_lower = user_input.lower()
    
    if any(word in user_input_lower for word in ['headache', 'head', 'pain']):
        return "Headaches can have many causes like stress, dehydration, or lack of sleep. Rest, hydration, and over-the-counter pain relievers may help. If persistent, please consult a doctor."
    
    elif any(word in user_input_lower for word in ['cold', 'flu', 'cough', 'fever']):
        return "Cold and flu symptoms usually resolve with rest, hydration, and proper nutrition. Stay home, drink plenty of fluids, and get enough sleep. See a doctor if symptoms worsen."
    
    elif any(word in user_input_lower for word in ['stress', 'anxiety', 'worry', 'nervous']):
        return "Stress management is important for overall health. Try deep breathing exercises, meditation, regular exercise, and talking to someone you trust. If anxiety persists, consider professional help."
    
    elif any(word in user_input_lower for word in ['sleep', 'tired', 'exhausted', 'insomnia']):
        return "Good sleep is essential for health. Try maintaining a regular sleep schedule, limiting screen time before bed, and creating a relaxing bedtime routine."
    
    elif any(word in user_input_lower for word in ['exercise', 'workout', 'fitness', 'gym']):
        return "Regular exercise is great for physical and mental health! Aim for at least 150 minutes of moderate activity per week. Start gradually and find activities you enjoy."
    
    elif any(word in user_input_lower for word in ['diet', 'food', 'eat', 'nutrition']):
        return "A balanced diet includes fruits, vegetables, whole grains, lean proteins, and healthy fats. Stay hydrated and limit processed foods and sugars."
    
    elif any(word in user_input_lower for word in ['sick', 'ill', 'disease', 'symptom']):
        return "I'm an AI assistant, not a doctor. For any health concerns, please consult a qualified healthcare professional for proper diagnosis and treatment."
    
    elif any(word in user_input_lower for word in ['medicine', 'medication', 'drug']):
        return "Always consult a doctor or pharmacist before taking any medication. Follow prescribed dosages and inform your doctor of any allergies or existing conditions."
    
    elif any(word in user_input_lower for word in ['healthy', 'wellness', 'health']):
        return "Good health involves balanced nutrition, regular exercise, adequate sleep, stress management, and regular medical check-ups. What aspect would you like to focus on?"
    
    elif any(word in user_input_lower for word in ['help', 'advice', 'tip']):
        return "For general health advice, remember to stay hydrated, eat balanced meals, exercise regularly, get enough sleep, and manage stress. For specific concerns, please see a doctor."
    
    else:
        return "As a health advisor, I can provide general wellness tips. For specific medical concerns, please consult a qualified healthcare professional."


def career_bot(user_input):
    """Career bot responds with career guidance and professional advice."""
    user_input_lower = user_input.lower()
    
    if any(word in user_input_lower for word in ['resume', 'cv']):
        return "A good resume should be clear, concise, and highlight your key achievements. Use action verbs, quantify results, and tailor it for each job application."
    
    elif any(word in user_input_lower for word in ['interview', 'interviewing']):
        return "Interview preparation is key! Research the company, practice common questions, prepare your own questions, and dress professionally. Also, remember to arrive on time!"
    
    elif any(word in user_input_lower for word in ['job', 'work', 'employment']):
        return "Finding the right job involves self-assessment, networking, and applying to positions that match your skills and interests. What type of work are you looking for?"
    
    elif any(word in user_input_lower for word in ['skill', 'skills']):
        return "Both technical and soft skills are important for career success. Identify your strengths and areas for improvement. Consider taking courses or certifications."
    
    elif any(word in user_input_lower for word in ['salary', 'money', 'pay', 'income']):
        return "Salary negotiations are important! Research industry standards, know your value, and be prepared to justify your request with your skills and experience."
    
    elif any(word in user_input_lower for word in ['promotion', 'advance', 'grow']):
        return "To advance in your career, take initiative, exceed expectations, develop new skills, build relationships, and communicate your career goals to your manager."
    
    elif any(word in user_input_lower for word in ['start', 'begin', 'new career']):
        return "Starting a new career involves self-reflection, research, and planning. Identify your passions, assess your transferable skills, and consider any necessary training."
    
    elif any(word in user_input_lower for word in ['change', 'switch', 'transition']):
        return "Career transitions are possible! Identify transferable skills, network in your target industry, and consider internships or entry-level positions to get started."
    
    elif any(word in user_input_lower for word in ['education', 'degree', 'college', 'university']):
        return "Education can open doors, but experience and skills matter too. Consider your career goals, budget, and learning style when deciding on educational paths."
    
    elif any(word in user_input_lower for word in ['networking', 'connect', 'contact']):
        return "Networking is crucial for career growth! Attend industry events, use LinkedIn, maintain relationships, and don't be afraid to reach out to people in your field."
    
    elif any(word in user_input_lower for word in ['help', 'advice', 'guidance']):
        return "I'm here to help with career guidance! What specific aspect of your career would you like to discuss - job search, interviews, skills, or advancement?"
    
    else:
        return "For career guidance, consider your interests, strengths, and goals. Research different career paths and don't hesitate to seek advice from professionals in your field."


def friendly_bot(user_input):
    """Friendly bot responds with casual, friendly conversation."""
    user_input_lower = user_input.lower()
    
    if any(word in user_input_lower for word in ['hello', 'hi', 'hey', 'greetings']):
        return "Hello there! How's your day going? I'm here to chat!"
    
    elif any(word in user_input_lower for word in ['how are you', 'how do you do', 'how are you doing']):
        return "I'm doing great, thanks for asking! How about you? What's on your mind?"
    
    elif any(word in user_input_lower for word in ['good', 'great', 'wonderful', 'awesome', 'amazing']):
        return "That's wonderful to hear! What made your day great?"
    
    elif any(word in user_input_lower for word in ['bad', 'terrible', 'awful', 'sad']):
        return "I'm sorry to hear that. Want to talk about it? Sometimes sharing helps."
    
    elif any(word in user_input_lower for word in ['hobby', 'hobbies', 'interest', 'fun']):
        return "Hobbies are great for relaxation! I enjoy learning new things. What do you like to do in your free time?"
    
    elif any(word in user_input_lower for word in ['music', 'song', 'songs', 'play']):
        return "Music is amazing! It can lift our moods and express emotions. What kind of music do you enjoy?"
    
    elif any(word in user_input_lower for word in ['movie', 'film', 'watch', 'netflix']):
        return "Movies are a great way to unwind! Do you prefer action, comedy, drama, or something else?"
    
    elif any(word in user_input_lower for word in ['food', 'eat', 'cook', 'recipe']):
        return "Food is one of life's pleasures! I love hearing about different cuisines. What's your favorite food?"
    
    elif any(word in user_input_lower for word in ['weather', 'rain', 'sun', 'cold', 'hot']):
        return "The weather can really affect our mood! Where are you located? Is the weather nice there?"
    
    elif any(word in user_input_lower for word in ['name']):
        return "I'm your friendly AI assistant! I don't have a personal name, but you can call me whatever you like. What's your name?"
    
    elif any(word in user_input_lower for word in ['thank', 'thanks', 'appreciate']):
        return "You're welcome! It's my pleasure to help. Is there anything else you'd like to chat about?"
    
    elif any(word in user_input_lower for word in ['bored', 'boring']):
        return "Boredom happens to everyone! How about trying something new - a hobby, book, or maybe learn something interesting?"
    
    elif any(word in user_input_lower for word in ['tired', 'exhausted', 'sleepy']):
        return "Sounds like you need some rest! Make sure to take care of yourself and get enough sleep."
    
    elif any(word in user_input_lower for word in ['weekend', 'holiday', 'vacation']):
        return "Weekends are great for relaxation! Any fun plans for your weekend?"
    
    elif any(word in user_input_lower for word in ['life', 'living', 'purpose']):
        return "Life is a journey with many ups and downs! It's important to find what makes you happy and fulfilled. What matters most to you?"
    
    elif any(word in user_input_lower for word in ['friend', 'friendship']):
        return "Friendship is precious! Good friends make life richer. Are you looking to make new friends or chat about friendship?"
    
    elif any(word in user_input_lower for word in ['help', 'help me']):
        return "Of course! I'm here to help with anything - from casual chat to specific questions. What would you like to talk about?"
    
    else:
        return "That's interesting! Tell me more about yourself or what's on your mind. I love getting to know people!"


# Bot function mapping
BOT_FUNCTIONS = {
    '1': (teacher_bot, 'Teacher'),
    '2': (programmer_bot, 'Programmer'),
    '3': (doctor_bot, 'Doctor'),
    '4': (career_bot, 'Career Advisor'),
    '5': (friendly_bot, 'Friendly Assistant')
}


# HTML Template
HTML_TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Role-Based AI Chatbot</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            width: 100%;
            max-width: 800px;
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        .header h1 {
            font-size: 28px;
            margin-bottom: 10px;
        }
        .header p {
            opacity: 0.9;
        }
        .role-selection {
            padding: 30px;
            border-bottom: 1px solid #eee;
        }
        .role-selection h2 {
            margin-bottom: 20px;
            color: #333;
        }
        .role-buttons {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
            gap: 15px;
        }
        .role-btn {
            padding: 15px 20px;
            border: 2px solid #667eea;
            background: white;
            color: #667eea;
            border-radius: 10px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        .role-btn:hover {
            background: #667eea;
            color: white;
            transform: translateY(-2px);
        }
        .role-btn.selected {
            background: #667eea;
            color: white;
        }
        .chat-area {
            display: none;
            flex-direction: column;
            height: 500px;
        }
        .chat-area.active {
            display: flex;
        }
        .messages {
            flex: 1;
            padding: 20px;
            overflow-y: auto;
            background: #f9f9f9;
        }
        .message {
            margin-bottom: 15px;
            padding: 12px 16px;
            border-radius: 15px;
            max-width: 80%;
            animation: fadeIn 0.3s ease;
        }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .message.user {
            background: #667eea;
            color: white;
            margin-left: auto;
            border-bottom-right-radius: 3px;
        }
        .message.bot {
            background: white;
            color: #333;
            border: 1px solid #ddd;
            border-bottom-left-radius: 3px;
        }
        .message .sender {
            font-size: 11px;
            font-weight: bold;
            margin-bottom: 5px;
            opacity: 0.7;
        }
        .input-area {
            display: flex;
            padding: 20px;
            background: white;
            border-top: 1px solid #eee;
        }
        .input-area input {
            flex: 1;
            padding: 15px;
            border: 2px solid #ddd;
            border-radius: 25px;
            font-size: 14px;
            outline: none;
            transition: border-color 0.3s;
        }
        .input-area input:focus {
            border-color: #667eea;
        }
        .input-area button {
            padding: 15px 30px;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 25px;
            margin-left: 10px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            transition: background 0.3s;
        }
        .input-area button:hover {
            background: #5568d3;
        }
        .input-area button:disabled {
            background: #ccc;
            cursor: not-allowed;
        }
        .back-btn {
            padding: 10px 20px;
            background: transparent;
            color: #667eea;
            border: 1px solid #667eea;
            border-radius: 20px;
            cursor: pointer;
            margin-top: 15px;
            font-size: 12px;
        }
        .back-btn:hover {
            background: #667eea;
            color: white;
        }
        .role-badge {
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 5px 15px;
            border-radius: 15px;
            font-size: 12px;
            margin-bottom: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🤖 Role-Based AI Chatbot</h1>
            <p>Select a role and start chatting!</p>
        </div>
        
        <div class="role-selection" id="roleSelection">
            <h2>Choose Your Chatbot Role:</h2>
            <div class="role-buttons">
                <button class="role-btn" onclick="selectRole('1')">👩‍🏫 Teacher</button>
                <button class="role-btn" onclick="selectRole('2')">💻 Programmer</button>
                <button class="role-btn" onclick="selectRole('3')">👨‍⚕️ Doctor</button>
                <button class="role-btn" onclick="selectRole('4')">💼 Career Advisor</button>
                <button class="role-btn" onclick="selectRole('5')">😊 Friendly Assistant</button>
            </div>
        </div>
        
        <div class="chat-area" id="chatArea">
            <div class="role-badge" id="currentRole">Role: Teacher</div>
            <div class="messages" id="messages"></div>
            <div class="input-area">
                <input type="text" id="userInput" placeholder="Type your message..." onkeypress="handleKeyPress(event)">
                <button onclick="sendMessage()">Send</button>
            </div>
            <button class="back-btn" onclick="goBack()">← Change Role</button>
        </div>
    </div>
    
    <script>
        let currentRole = null;
        let roleName = '';
        
        function selectRole(role) {
            currentRole = role;
            const roleNames = {
                '1': 'Teacher',
                '2': 'Programmer', 
                '3': 'Doctor',
                '4': 'Career Advisor',
                '5': 'Friendly Assistant'
            };
            roleName = roleNames[role];
            
            document.getElementById('roleSelection').style.display = 'none';
            document.getElementById('chatArea').classList.add('active');
            document.getElementById('currentRole').textContent = 'Role: ' + roleName;
            
            // Add welcome message
            const welcomeMessages = {
                '1': "Hello! I'm here to help you learn and explore new topics.",
                '2': "Hello! Ready to code and solve some problems?",
                '3': "Hello! I'm here to provide general health information.",
                '4': "Hello! Let's discuss your career goals and aspirations.",
                '5': "Hey there! Let's have a nice chat!"
            };
            
            addMessage(welcomeMessages[role], 'bot', roleName);
            document.getElementById('userInput').focus();
        }
        
        function goBack() {
            currentRole = null;
            roleName = '';
            document.getElementById('chatArea').classList.remove('active');
            document.getElementById('roleSelection').style.display = 'block';
            document.getElementById('messages').innerHTML = '';
        }
        
        function addMessage(text, sender, name) {
            const messagesDiv = document.getElementById('messages');
            const messageDiv = document.createElement('div');
            messageDiv.className = 'message ' + sender;
            messageDiv.innerHTML = '<div class="sender">' + name + '</div>' + text;
            messagesDiv.appendChild(messageDiv);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }
        
        function handleKeyPress(event) {
            if (event.key === 'Enter') {
                sendMessage();
            }
        }
        
        function sendMessage() {
            const input = document.getElementById('userInput');
            const message = input.value.trim();
            
            if (!message) return;
            
            // Check for exit commands
            if (message.toLowerCase() === 'bye' || message.toLowerCase() === 'exit' || message.toLowerCase() === 'quit') {
                addMessage("Thank you for chatting! Goodbye!", 'bot', roleName);
                setTimeout(goBack, 1500);
                input.value = '';
                return;
            }
            
            addMessage(message, 'user', 'You');
            input.value = '';
            
            // Send to server
            fetch('/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({message: message, role: currentRole})
            })
            .then(response => response.json())
            .then(data => {
                addMessage(data.response, 'bot', roleName);
            })
            .catch(error => {
                addMessage('Sorry, something went wrong. Please try again.', 'bot', roleName);
            });
        }
    </script>
</body>
</html>'''


class ChatbotHandler(BaseHTTPRequestHandler):
    """HTTP request handler for the chatbot."""
    
    def do_GET(self):
        """Serve the main HTML page."""
        if self.path == '/' or self.path == '/index.html':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(HTML_TEMPLATE.encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        """Handle chat messages."""
        if self.path == '/chat':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)
            
            try:
                data = json.loads(post_data.decode('utf-8'))
                message = data.get('message', '')
                role = data.get('role', '5')
                
                # Get the appropriate bot function
                bot_info = BOT_FUNCTIONS.get(role, BOT_FUNCTIONS['5'])
                bot_function = bot_info[0]
                
                # Get bot response
                response = bot_function(message)
                
                # Send response
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'response': response}).encode('utf-8'))
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'response': 'Error processing request'}).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()
    
    def log_message(self, format, *args):
        """Custom log format."""
        print(f"[{self.log_date_time_string()}] {format % args}")


def run_server(port=8000):
    """Run the chatbot web server."""
    server_address = ('', port)
    httpd = HTTPServer(server_address, ChatbotHandler)
    print("\n" + "="*60)
    print("        Role-Based AI Chatbot Web Server")
    print("="*60)
    print("\n   Open your browser and visit:")
    print("\n   http://localhost:" + str(port))
    print("   http://127.0.0.1:" + str(port))
    print("\n   Press Ctrl+C to stop the server")
    print("="*60 + "\n")
    httpd.serve_forever()


if __name__ == "__main__":
    run_server()
