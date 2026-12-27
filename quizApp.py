# add more 20 questions (done)
# fix the wordings (done)
# add topics and let the user choose a topic (functions)
# save the result of quizzes

print("Quiz app")
print("Each correct answer earns you 1 point your score starts at 0")
#  easy
questions = [
    ("Who is the father of computer ",["Charles Babage","Allan Turing","Bill Gates" ], "a"),
    ("Who is the father of algebra ", ["Euclid", "Al-Khwarizmi", "Pythagoras"], "b"),
    ("Which planet is known as the Red Planet?", ["Venus", "Jupiter", "Mars"], "c"),
    ("What is largest ocean in the world?",["Venus", "Jupiter", "Mars"], "c"),
    ("How many sides does a hexagon has?", ["Five", "Six", "Eight"],"b"),
    ("Which gas do plants absorb?", ["Oxygen", "Nitrogen", "Carbon dioxide"],"c"),
    ("What is the capital of japan?", ["Tokyo", "Seoul", "Beijing"], "a"),
    ("Which is the largest organ in human body?", ["Heart", "Skin", "Liver"],"b"),
    ("What is the chemical symbol of gold?", ["Ag", "Fe", "Au"], "c"),
    ("How many contents are there?", ["Five", "Six", "Seven"], "c"),
    ("Which is the fastest land animal?", ["Lion", "Cheetah", "Horse"], "b"),
    ("Who invented the telephone?", ["Alexander Graham Bell", "Thomas Edison", "Nikola Tesla"], "a"),
    ("What is the boiling point of water at sea level?", ["50°C", "90°C", "100°C"], "c"),
    ("Which country is known as the Land of the Rising Sun?", ["China", "Japan", "Thailand"], "b"),
    ("What is the smallest prime number?", ["0", "1", "2"], "c"),
    ("Which organ pumps blood throughout the body?", ["Lungs", "Heart", "Brain"], "b"),
    ("How many colors are there in a rainbow?", ["Seven", "Five", "Nine"], "a"),
    ("Which language is mainly used to structure web pages?", ["Python", "HTML", "C++"], "b"),
    ("What is the square root of 144?", ["10", "11", "12"], "c"),
    ("Which is the largest mammal in the world?", ["Elephant", "Giraffe", "Blue whale"], "c")
]

total_score=0
for question, options, ans in questions:
    user_answer = input(f'''{question}
    a) {options[0]},
    b) {options[1]},
    c) {options[2]} ''').lower().strip()
    # print("choose a option",ans)
   
    if user_answer==ans: 
        total_score+=1
        print(f"Correct! Your total score so far is: {total_score}")      
    else:
        print("your ans is wrong correct ans is", ans)





# Question1 = input().lower()
# if Question1=="charles babage":
#     print("Correct")
# else:
#     print("Father of computer is CHARLES BABAGE not", Question1)
# Question2 = input("When was the first known use of the word 'quiz'? ")
# if Question2=="1781":
#     print("Correct!")
# else:
#     print("Wrong answer")
         
  