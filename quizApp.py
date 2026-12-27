print("Quiz app")


questions = [
    ("Who is the father of computer ",["charles babage","you","ME" ]),
    ("Who is the father of algebra ", "al khuwarz mi")

]


for question, ans in questions:
    user_answer = input(f'''{question}
    {ans[0]},
    {ans[1]},
    {ans[2]} ''')
    # print("choose a option",ans)
    if user_answer==ans:
        print("Correct")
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
         
  