
# Creating a list containing dictionaries to store individual question, answer and options.

questions = [
  {
    "question" : "What is the tallest mountain in the world?",
    "options" : ["A. Mount Everest", "B. Kilamanjaro", "C. Annapurna", "D. Lhotse"],
    "answer" : "A"
  },
  {
    "question" : "What is the full form of the UN?",
    "options" : ["A. Unified Nepal", "B. United Nationality", "C. United Nations", "D. Unappealing Necklace"],
    "answer" : "C"
  },
  {
    "question" : "Who developed the theory of relativity?",
    "options" : ["A. Newton", "B. Einstein", "C. G. Galelio", "D. Arya Chataut"],
    "answer" : "B"
  },
  { 
    "question" : "What is the largest ocean in the world?",
    "options" : ["A. Atlantic Ocean", "B. Indian Ocean", "C. Pascific Ocean", "D. Arctic Ocean"],
    "answer" : "C"
  },
  {
    "question" : "Who invented the telephone?",
    "options" : ["A. Alexander Graham Bell", "B. Nikola Tesla", "C. Alex Turing", "D. Picaso"],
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

# For displaying the correct answers for the wrongly answered questions

for i, q in enumerate(questions):
  if user_answer[i] != q["answer"]:
    print(f"{q["question"]} -  {q["answer"]}")
