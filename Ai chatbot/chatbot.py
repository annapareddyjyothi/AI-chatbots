import random
from nltk.chat.util import Chat, reflections

pairs = [

[
r"hi|hello|hey",
["Hello!", "Hi there!", "Hey! How can I help you?"]
],

[
r"what is your name",
["I am an AI chatbot created using Python."]
],

[
r"how are you",
["I am fine. Thank you!"]
],

[
r"what can you do",
["I can answer simple questions and chat with you."]
],

[
r"(.*) help (.*)",
["I can help you with basic questions."]
],

[
r"quit",
["Goodbye! Have a nice day."]
]

]

print("AI Chatbot: Hello! Type 'quit' to exit.")

chat = Chat(pairs, reflections)
chat.converse()