print("welcome to chatbot...!")
while True:
    user=input("you : ").lower()

    if  "hello" in user:
        print("bot : how are you ? \n")
    elif  "fine" in user:
        print("bot : great to hearthat. what can i help ? \n")
    elif  "free" in user:
        print("bot : can i suggest some interestd things? \n")
    elif  "yes" in user:
        print("bot : you can play UNO , read a book , go for a walk and do some activities you like ..! \n")
    elif  "okay" in user:
        print("bot : yaaa! \n")
    elif user=="book" in user:
        print("bot : ofcource.. ! you can read books likes WINGS,HERRY POTTER,OUT OF DREAMS etc... \n")
    elif  "thank you" in user:
        print("bot : your welcome...! you want some other help from me ? \n")
    elif  "no" in user:
        print("bot : ohkay then \n")
    elif  "bye" in user:
        print("bot : good byeee...!\n")
    elif  "age" in user:
        print("bot : sorry! i can't understand youe question...! \n")
        break
    else:
        print("byeee...!")
    

