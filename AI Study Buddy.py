#Rule Based AI Python ChatBot

import datetime
import time

name= input("Welcome!, Enter your name : ")
presentHour= datetime.datetime.now().hour

if 5 <= presentHour <= 12:
    print("Good morning,", name)
elif 12 <= presentHour <= 17:
    print("Good afternoon,", name)
elif 17 <= presentHour <= 21:
    print("Good evening,", name)
else:
    print("Good night,", name)

print("Namaste! Welcome to your ChatBuddy. ")
print("You can ask me basic questions. Type 'bye' to exit from the bot.\n")

#Chatbot Memory Creation [dictionary of responses]
responses={
    "hello":"Hi, welcome! How can I help you today?",
    "how are you":"I'm doing great! Thanks for asking.",
    "who are you":"I am ChatBuddy, a Python-based assistant.",
    "motivate me":"Stay consistent - your project will pay off.",
    "happy":"That's great to hear! Keep smiling.",
    "sad": "I'm sorry you're feeling sad. Things will get better.",
    "what are functions":"A function is a reusable block of code.",
    "what is python": "Python is a high-level, easy-to-learn programming language.",
    "what is loop": "A loop is used to repeat a block of code.",
    "what is dictionary":"A dictionary stores data in key-value pairs.",
}


#Function to get chatbot response

def getResponseOfBot(userQuestion):
    userQuestion=userQuestion.lower()

    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]
        
    return "I am not able to answer that yet. I am still in learning."

#Chat Loop
while True:
    userInput=input("Please ask your question:\n")

#Exit condition
    if "bye" in userInput.lower():
       print("Bot Response: Goodbye! Have a nice day.")
       break

    time.sleep(1) #1-second delay
    reply= getResponseOfBot(userInput)
    print("Bot Response:",reply)
