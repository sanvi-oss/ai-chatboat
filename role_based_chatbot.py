"""
Role-Based AI Chatbot
A simple rule-based chatbot that responds differently based on selected role.
"""

import re


def teacher_bot(user_input):
    """Teacher bot responds with educational and learning-focused responses."""
    user_input_lower = user_input.lower()
    
    # Pattern matching for different topics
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
    
    # Pattern matching for programming topics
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
    
    # Pattern matching for health topics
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
    
    # Pattern matching for career topics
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
    
    # Pattern matching for casual conversation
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


def get_bot_function(role):
    """Return the appropriate bot function based on role selection."""
    if role == '1':
        return teacher_bot, "Teacher"
    elif role == '2':
        return programmer_bot, "Programmer"
    elif role == '3':
        return doctor_bot, "Doctor"
    elif role == '4':
        return career_bot, "Career Advisor"
    elif role == '5':
        return friendly_bot, "Friendly Assistant"
    else:
        return None, None


def display_role_menu():
    """Display the role selection menu."""
    print("\n" + "=" * 50)
    print("       Welcome to Role-Based AI Chatbot!")
    print("=" * 50)
    print("\nPlease select a role:")
    print("1. Teacher")
    print("2. Programmer")
    print("3. Doctor")
    print("4. Career Advisor")
    print("5. Friendly Assistant")
    print("\n" + "-" * 50)


def get_user_role():
    """Get and validate user's role selection."""
    while True:
        role = input("\nEnter your choice (1-5): ").strip()
        bot_function, role_name = get_bot_function(role)
        
        if bot_function:
            return bot_function, role_name
        else:
            print("\nInvalid selection! Please choose a number between 1 and 5.")
            print("Try again...")


def run_chatbot():
    """Main function to run the chatbot."""
    # Display welcome message and role menu
    display_role_menu()
    
    # Get user's role selection
    bot_function, role_name = get_user_role()
    
    # Start conversation
    print("\n" + "=" * 50)
    print(f"You've selected: {role_name}")
    print("=" * 50)
    print("\nType 'bye', 'exit', or 'quit' to end the conversation.")
    print("-" * 50)
    
    # Print role-specific greeting
    if role_name == "Teacher":
        print("\nTeacher: Hello! I'm here to help you learn and explore new topics.")
    elif role_name == "Programmer":
        print("\nProgrammer: Hello! Ready to code and solve some problems?")
    elif role_name == "Doctor":
        print("\nDoctor: Hello! I'm here to provide general health information.")
    elif role_name == "Career Advisor":
        print("\nCareer Advisor: Hello! Let's discuss your career goals and aspirations.")
    elif role_name == "Friendly Assistant":
        print("\nFriendly Assistant: Hey there! Let's have a nice chat!")
    
    print("-" * 50)
    
    # Main conversation loop
    while True:
        # Get user input
        user_input = input("\nYou: ").strip()
        
        # Check if user wants to exit
        if user_input.lower() in ['bye', 'exit', 'quit']:
            print("\n" + "=" * 50)
            print(f"Thank you for chatting with me as your {role_name}!")
            print("Have a great day! Goodbye!")
            print("=" * 50)
            break
        
        # Check for empty input
        if not user_input:
            print("Please enter a message. Type 'bye' to exit.")
            continue
        
        # Get bot response
        response = bot_function(user_input)
        
        # Display bot response
        print(f"\n{role_name}: {response}")


# Main entry point
if __name__ == "__main__":
    run_chatbot()
