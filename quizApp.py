print("Quiz app")
print("by each correct answer u will get 1 more point scores start from 0")
questions = [
    ("Who is the father of computer ",["charles babage","you","Me" ], "a"),
    ("Who is the father of algebra ", ["al", "khuwarz", "mi"], "c")
]


for question, options, ans in questions:
    user_answer = input(f'''{question}
    a) {options[0]},
    b) {options[1]},
    c) {options[2]} ''').lower().strip()
    # print("choose a option",ans)
    if user_answer==ans:
        total_score=0
        print("Correct and u got 1 more point", total_score)
        total_score+=1
    else:
        print("Wrong")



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
         
  