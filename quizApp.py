import random

print("~~~~~~~~~~~ \n")
print("Quiz app \n")
print("~~~~~~~~~~~ \n")

print("|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| \n")
print("Each correct answer earns you 1 point your score starts at 0 \n")
print("|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| \n")

print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> \n")
print("There are 20 questions in each level \n")
print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> \n")

def wholeApp():
    global total_score
    total_score=0
    user_choice = input("Which level would you like to play: Easy, Medium, or Difficult? ").lower()
    easy_questions = [
                ("Who is the father of computer ",["Charles Babage","Allan Turing","Bill Gates" ], "a"),
                ("Who is the father of algebra ", ["Euclid", "Al-Khwarizmi", "Pythagoras"], "b"),
                ("Which planet is known as the Red Planet?", ["Venus", "Jupiter", "Mars"], "c"),
                ("What is largest ocean in the world?", ["Pacific Ocean", "Atlantic Ocean", "Indian Ocean"], "a"),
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

        # medium
    medium_questions = [
            ("What is the value of 15 squared?",["225", "215", "250"], "a" ),
            ("Which part of the computer performs calculations?", ["Monitor", "CPU", "Keyboard"], "b"),
            ("What is the chemical symbol for sodium?", ["So", "S", "Na"], "c"),
            ("Which is the longest river in Africa?", ["Nile", "Amazon", "Yangtze"], "a"),
            ("How many bits are there in one byte?", ["4", "8", "16"], "b"),
            ("Which planet has the most prominent ring system?", ["Mars", "Venus", "Saturn"], "c"),
            ("What is the square root of 625?", ["25", "35", "15"], "a"),
            ("Which organ produces insulin?", ["Liver", "Pancreas", "Kidney"], "b"),
            ("What is the SI unit of force?", ["Joule", "Watt", "Newton"], "c"),
            ("Which country has Canberra as its capital?", ["Australia", "Canada", "Austria"], "a"),
            ("What is the value of 2 to the power of 5?", ["16", "32", "64"], "b"),
            ("Which gas is most abundant in Earth's atmosphere?", ["Oxygen", "Carbon dioxide", "Nitrogen"], "c"),
            ("What is the main function of red blood cells?", ["Transport oxygen", "Fight infections", "Digest food"], "a"),
            ("Which programming language is known for its use in web styling?", ["Python", "CSS", "C++"], "b"),
            ("What is the sum of the interior angles of a triangle?", ["90 degrees", "360 degrees", "180 degrees"], "c"),
            ("Which layer of Earth lies directly beneath the crust?", ["Mantle", "Core", "Atmosphere"], "a"),
            ("What is the capital of South Korea?", ["Tokyo", "Seoul", "Bangkok"], "b"),
            ("Which instrument measures atmospheric pressure?", ["Thermometer", "Hygrometer", "Barometer"], "c"),
            ("What is the freezing point of water in Celsius?", ["0°C", "10°C", "32°C"], "a"),
            ("Which data structure stores elements as key-value pairs in Python?", ["List", "Dictionary", "Tuple"], "b")
        ]

    difficult_questions=[
            ("What is the derivative of x²?", ["x", "2x", "x³"], "b"),
            ("Which element has the atomic number 26?", ["Iron", "Copper", "Zinc"], "a"),
            ("What is the binary representation of decimal 10?", ["1011", "1001", "1010"], "c"),
            ("Which scientist proposed the theory of general relativity?", ["Isaac Newton", "Albert Einstein", "Galileo Galilei"], "b"),
            ("What is the SI unit of electrical capacitance?", ["Farad", "Ohm", "Volt"], "a"),
            ("Which organelle is responsible for photosynthesis?", ["Mitochondria", "Ribosome", "Chloroplast"], "c"),
            ("What is the value of 0 factorial (0!)?", ["0", "1", "Undefined"], "b"),
            ("Which of these is an irrational number?", ["√2", "4", "0.5"], "a"),
            ("What is the time complexity of binary search in a sorted array?", ["O(n)", "O(n²)", "O(log n)"], "c"),
            ("Which type of bond involves the sharing of electrons?", ["Ionic bond", "Covalent bond", "Metallic bond"], "b"),
            ("What is the approximate speed of light in a vacuum?", ["300,000 km/s", "150,000 km/s", "30,000 km/s"], "a"),
            ("Which scientist discovered penicillin?", ["Louis Pasteur", "Marie Curie", "Alexander Fleming"], "c"),
            ("What is the chemical formula of sulfuric acid?", ["HCl", "H₂SO₄", "HNO₃"], "b"),
            ("Which Python data type is immutable?", ["Tuple", "List", "Dictionary"], "a"),
            ("What is the closest star to Earth after the Sun?", ["Sirius", "Betelgeuse", "Proxima Centauri"], "c"),
            ("Which layer of the atmosphere contains the ozone layer?", ["Troposphere", "Stratosphere", "Mesosphere"], "b"),
            ("What is the value of the derivative of sin(x)?", ["cos(x)", "-cos(x)", "tan(x)"], "a"),
            ("Which part of the neuron receives signals from other neurons?", ["Axon", "Myelin sheath", "Dendrites"], "c"),
            ("What is the deepest known oceanic trench?", ["Tonga Trench", "Mariana Trench", "Java Trench"], "b"),
            ("Which SQL command is used to retrieve data from a database?", ["SELECT", "DELETE", "UPDATE"], "a")
        ]

    
    def logic(questions):
        global total_score
        
        for question, options, ans in questions:
          while True:
            user_answer = input(f'''{question}
            a) {options[0]},
            b) {options[1]},
            c) {options[2]} ''').lower().strip()
            if user_answer not in ["a","b","c"]:
                print("Choose a option a, b or c")
                continue
            break
            
                
        
          if user_answer==ans: 
                total_score+=1
                print(f"Correct! Your total score so far is: {total_score}")      
          else:
                print("Your answer is incorrect. The correct answer is:", ans)

       

    def easy():
        random.shuffle(easy_questions)
        logic(easy_questions)

    def medium():
        random.shuffle(medium_questions)
        logic(medium_questions)

    def difficult():
        random.shuffle(difficult_questions)
        logic(difficult_questions)

        
    if user_choice=="easy":
        easy()
    elif user_choice=="medium":
        medium()
    elif user_choice=="difficult":
        difficult()
       
    print("---------------------------")
    print("Your Final Result")
    print("---------------------------")
    print("Total question: 20")
    print("Total score:", total_score)
    print("Incorrect answers:", 20 - total_score)
    print("Your score:", total_score, "/ 20")

    


wholeApp()


def replay():
    user_need = input("Do you wanna play again yes or no ").lower()
    if user_need=="yes":
        wholeApp()
    elif user_need=="no":
        print("Wait... you didn't like my game? I'm heartbroken! 😭💔")
    else:
        print("wrong choice")

replay()

