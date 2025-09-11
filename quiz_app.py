
# Creating a list containing dictionaries to store individual question, answer and options.

questions = [
  {
    "question" : "What is the tallest mountain in the world?",
    "options" : ["Mount Everest", "Kilamanjaro", "Annapurna", "Lhotse"],
    "answer" : "A"
  },
  {
    "question" : "What is the full form of the UN?",
    "options" : ["Unified Nepal", "United Nationality", "United Nations", "Unappealing Necklace"],
    "answer" : "C"
  },
  {
    "question" : "Who developed the theory of relativity?",
    "options" : ["Newton", "Einstein", "G. Galelio", "Arya Chataut"],
    "answer" : "B"
  },
  { 
    "question" : "What is the largest ocean in the world?",
    "options" : ["Atlantic Ocean", "Indian Ocean", "Pascific Ocean", "Arctic Ocean"],
    "answer" : "C"
  },
  {
    "question" : "Who invented the telephone?",
    "options" : ["Alexander Graham Bell", "Nikola Tesla", "Alex Turing", "Picaso"],
    "answer" : "A"
  }
]
# Main Program

# Initializing user input and score 

score = 0
user_answer = []

# Using loop to ask questions one after another while displaying their options

for q in questions:
  print(q["question"])
  for option in q["options"]:
      print(option)
  answer = input("Enter your answer choice: ").upper()
  user_answer.append(answer)
  if answer == q["answer"]:
      score += 1

# Displaying the final score
print(f"The final score is {score} out of {len(questions)}")

