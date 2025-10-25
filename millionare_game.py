#this is my secound project aftyer long struggle i made i
# 
# Remember you can do it

quiz = [
    ["What is the capital city of Nepal?",
     "Kathmandu", "Pokhara", "Lalitpur", "Bhaktapur", "A"],

    ["Which is the highest mountain in Nepal?",
     "K2", "Mount Everest", "Kanchenjunga", "Makalu", "B"],

    ["What is the currency of Nepal?",
     "Rupee", "Dollar", "Yen", "Taka", "A"],

    ["Which is the national flower of Nepal?",
     "Sunflower", "Lali Gurans (Rhododendron)", "Lotus", "Jasmine", "B"],

    ["Who is known as the 'Light of Asia' born in Nepal?",
     "Gautam Buddha", "Mahatma Gandhi", "Confucius", "Dalai Lama", "A"],

]#these are the set of lisy
# These are the answer letters
options = ["A", "B", "C", "D"]
prizes=[30,50,100,400,500]
score =0 
total_prize = 0
for i in range(len(quiz)):
    country = quiz[i]
    print(country[0])
    print(f" a.{country[1]}")
    print(f" b.{country[2]}")
    print(f" c.{country[3]}")
    print(f" d.{country[4]}")
    answer = int(input("enter the value which you want to choose 1 for a  2 for b 3 for  4 for d"))
    if answer in [1, 2, 3, 4]:
     selected = options[int(answer)-1]
     if selected == country[5]:
       print("you guess the correct answer")
       score+=1   
       total_prize += prizes[i]
     else:
        print("you guess the wrong answer please try again")
    else:
       print("invalid input. pleas enter the integer number 1,2,3,4")

# Final summary
print(f" Quiz Over! You got {score} correct answers.")
print(f" Total prize won: ₹{total_prize}")      
