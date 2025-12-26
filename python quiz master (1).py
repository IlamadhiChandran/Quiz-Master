import sys
import mysql.connector as mys
mycon=mys.connect(host='localhost',user='root',password='root',database='QUIZ')
if mycon.is_connected():
    print("Connection Successful")
else:
    print("Error.....Not yet connected")
cur=mycon.cursor()


#To start the program
def Home():
    while True:
        print("Welcome to Quiz Master")
        print("1. Enter Questions")
        print("2. Take Quiz")
        print("3. Exit")
        f=int(input("Enter your choice: "))
        if f==1:
            QUESTION()
        elif f==2:
            QUIZ()
        elif f==3:
            print("Exiting the Quiz")
            EXIT()
        else:
            print("Wrong option")
            Home()

            
#To Exit the program
def EXIT():
    sys.exit()


#To enter the questions
def QUESTION():
    while True:
        print("Menu")
        print("1.Kid")
        print("2.Teen")
        print("3.Adult")
        ch=int(input("Enter your option:"))
        if ch==1:
            KID_QUESTION()
        elif ch==2:
            TEEN_QUESTION()
        elif ch==3:
            ADULT_QUESTION()
        else:
            print("Wrong option")
    Home()


#To Take Quiz
def QUIZ():
    print("WELCOME TO THE PLACE WHERE WE CAN LEARN WHILE PLAYING")
    name=input("Enter your Name:")
    age=int(input("Enter your Age:"))
    try:
        if age<13:
            KID()
        elif age>=13 and age<=19:
            TEEN()
        else:
            ADULT()
    except Exception as e:
        print("Error:", e)
    finally:
        print("Thank You")
    

#To choose Category for entering the questions
#KIDS
def KID_QUESTION():
    while True:
        print("Choose a category to enter questions:")
        print("1.Science")
        print("2.Nature")
        print("3.Cartoon")
        print("4.Animals")
        print("5.General Knowledge")
        ch=int(input("Enter your option:"))
        try:
            if ch==1:
                KID_SCIENCE_QUESTION()
            elif ch==2:
                KID_NATURE_QUESTION()
            elif ch==3:
                KID_CARTOON_QUESTION()
            elif ch==4:
                KID_ANIMAL_QUESTION()
            elif ch==5:
                KID_GK_QUESTION()
            else:
                print("Wrong option")
        except Exception as e:
            print("Error:", e)
        finally:
            a=input("Are you willing to continue(Y/N):")
            if a.upper()=='Y':
                KID_QUESTION()
            else:
                print("Thank You")
                Home()
       

#TEENAGERS
def TEEN_QUESTION():
    while True:
        print("Choose a category to enter questions:")
        print("1.Sports")
        print("2.Arts")
        print("3.Technology")
        print("4.History")
        print("5.Food")
        ch=int(input("Enter your option:"))
        try:
            if ch==1:
                TEEN_SPORTS_QUESTION()
            elif ch==2:
                TEEN_ARTS_QUESTION()
            elif ch==3:
                TEEN_TECH_QUESTION()
            elif ch==4:
                TEEN_HISTORY_QUESTION()
            elif ch==5:
                TEEN_FOOD_QUESTION()
            else:
                print("Wrong option")
        except Exception as e:
            print("Error:", e)
        finally:
            a=input("Are you willing to continue(Y/N):")
            if a.upper()=='Y':
                TEEN_QUESTION()
            else:
                print("Thank You")
                Home()


#ADULTS
def ADULT_QUESTION():
    while True:
        print("Choose a category to enter questions:")
        print("1.Sports")
        print("2.Technology")
        print("3.Travel")
        print("4.Literature")
        print("5.General Knowledge")
        ch=int(input("Enter your option:"))
        try:
            if ch==1:
                ADULT_SPORTS_QUESTION()
            elif ch==2:
                ADULT_TECH_QUESTION()
            elif ch==3:
                ADULT_TRAVRL_QUESTION()
            elif ch==4:
                ADULT_LITERATURE_QUESTION()
            elif ch==5:
                ADULT_GK_QUESTION()
            else:
                print("Wrong option")
        except Exception as e:
            print("Error:", e)
        finally:
            a=input("Are you willing to continue(Y/N):")
            if a.upper()=='Y':
                ADULT__QUESTION()
            else:
                print("Thank You")
                Home()


#To access Quiz for kids
def KID():
    ab="Y"
    while ab.upper()=="Y":
        print("Choose a category to take quiz:")
        print("1.Science")
        print("2.Nature")
        print("3.Cartoon")
        print("4.Animals")
        print("5.General Knowledge")
        ch=int(input("Enter your option:"))
        try:
            if ch==1:
                KID_SCIENCE_QUIZ()
            elif ch==2:
                KID_NATURE_QUIZ()
            elif ch==3:
                KID_CARTOON_QUIZ()
            elif ch==4:
                KID_ANIMAL_QUIZ()
            elif ch==5:
                KID_GK_QUIZ()
            else:
                print("Wrong option")
        except Exception as e:
            print("Error:", e)
        finally:
            ab=input("Are you willing to try other categories!!..(Y/N):")
            if ab.upper()=='Y':
                KID()
            else:
                Home()


#To access quiz for teenagers
def TEEN():
    ab="Y"
    while ab.upper()=="Y":
        print("Choose a category to take quiz:")
        print("1.Sports")
        print("2.Arts")
        print("3.Technology")
        print("4.History")
        print("5.Food")
        ch=int(input("Enter your option:"))
        try:
            if ch==1:
                TEEN_SPORTS_QUIZ()
            elif ch==2:
                TEEN_ART_QUIZ()
            elif ch==3:
                TEEN_TECH_QUIZ()
            elif ch==4:
                TEEN_HISTORY_QUIZ()
            elif ch==5:
                TEEN_FOOD_QUIZ()
            else:
                print("Wrong option")
        except Exception as e:
            print("Error:", e)
        finally:
            ab=input("Are you willing to try other categories!!..(Y/N):")
            if ab.upper() == 'Y':
                TEEN()
            else:
                Home()
                

#To access quiz for adults
def ADULT():
    ab="Y"
    while ab.upper()=="Y":
        print("Choose a category to take Quiz:")
        print("1.Sports")
        print("2.Technology")
        print("3.Travel")
        print("4.Literature")
        print("5.General Knowledge")
        ch=int(input("Enter your option:"))
        try:
            if ch==1:
                ADULT_SPORTS_QUIZ()
            elif ch==2:
                ADULT_TECH_QUIZ()
            elif ch==3:
                ADULT_TRAVEL_QUIZ()
            elif ch==4:
                ADULT_LITERATURE_QUIZ()
            elif ch==5:
                ADULT_GK_QUIZ()
            else:
                print("Wrong option")
        except Exception as e:
            print("Error:", e)
        finally:
            ab=input("Are you willing to try other categories!!..(Y/N):")
            if ab.upper() == 'Y':
                ADULT()
            else:
                Home()


#To add questions for kids
#SCIENCE
def KID_SCIENCE_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("INSERT INTO KIDSCIENCE VALUES(%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper()=='Y':
            kidsciques()
        else:
            Home()
        
        
#NATURE
def KID_NATURE_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("INSERT INTO KIDNATURE VALUES(%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            kidnatques()
        else:
            Home()


#CARTOON   
def KID_CARTOON_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into KIDCARTOON values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            kidcarques()
        else:
            Home()

        
#ANIMALS
def KID_ANIMAL_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into KIDANIMAL values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            kidaniques()
        else:
            Home()


#GENERAL KNOWLEDGE
def KID_GK_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (1,2,3,4):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into KIDGK values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            kidgkques()
        else:
            Home()


#To add questions for teenagers
#SPORTS
def TEEN_SPORTS_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into TEENSPORT values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            teenspoques()
        else:
            Home()


#ARTS        
def TEEN_ART_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into TEENART values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            teenartques()
        else:
            Home()


#TECHNOLOGY        
def TEEN_TECH_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into TEENTECH values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            teentechques()
        else:
            Home()


#HISTORY        
def TEEN_HISTORY_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into TEENHISTORY values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            teenhisques()
        else:
            Home()


#FOOD       
def TEEN_FOOD_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into TEENFOOD values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            teennatques()
        else:
            Home()


#To add questions for adults
#SPORTS
def ADULT_SPORTS_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into ADULTSPORT values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            aduspoques()
        else:
            Home()

        
#TECHNOLOGY   
def ADULT_TECH_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into ADULTTECH values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            adutechques()
        else:
            Home()


#TOURISM AND TRAVEL        
def ADULT_ART_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into ADULTTRAVEL values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            adutraques()
        else:
            Home()


#LITERATURE        
def ADULT_LITERATURE_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into ADULTLIT values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            adulitques()
        else:
            Home()


#GENERAL KNOWLEDGE        
def ADULT_GK_QUESTION():
    ch='Y'
    print("Welcome to Question Portal")
    while ch.upper()=='Y':
        print("***********************")
        q=input("Enter the question :")
        op1=input("Enter the option A :")
        op2=input("Enter the option B :")
        op3=input("Enter the option C :")
        op4=input("Enter the option D :")
        ans=0
        while ans==0:
            op=input("Which option is correct answer (A,B,C,D):")
            if op=='A':
                ans=op1
            elif op=='B':
                ans=op2
            elif op=='C':
                ans=op3
            elif op=='D':
                ans=op4
            else:
                print("Please choose the correct option as answer")
        qid=(cur.rowcount)+1
        cur.execute("Insert into ADULTGK values (%s,%s,%s,%s,%s,%s,%s)",(qid,q,op1,op2,op3,op4,ans))
        mycon.commit()
        ch=input("Question added successfully.. Do you want to add more (Y/N):")
        if ch.upper() == 'Y':
            adugkques()
        else:
            Home()
            

#To access quiz for kids
#SCIENCE        
def KID_SCIENCE_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM KIDSCIENCE;")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        ques = data[i]
        cur.execute("SELECT * FROM KIDSCIENCE WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)
        

#NATURE
def KID_NATURE_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM KIDNATURE")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM KIDNATURE WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)       


#CARTOON       
def KID_CARTOON_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM KIDCARTOON")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM KIDCARTOON WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#ANIMALS        
def KID_ANIMAL_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM KIDANIMAL")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM KIDANIMAL WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#GENERAL KNOWLEDGE       
def KID_GK_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM KIDGK")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM KIDGK WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#To access quiz for teenagers
#SPORTS
def TEEN_SPORTS_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM TEENSPORT")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM TEENSPORT WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#ATRS
def TEEN_ART_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM TEENART")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM TEENART WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#TECHNOLOGY
def TEEN_TECH_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM TEENTECH")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM TEENTECH WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#HISTORY
def TEEN_HISTORY_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM TEENHISTORY")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM TEENHISTORY WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#FOOD
def TEEN_FOOD_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM TEENFOOD")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM TEENFOOD WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#To access quiz for adults
#SPORTS
def ADULT_SPORTS_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM ADULTSPORT")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM ADULTSPORT WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#TECHNOLOGY
def ADULT_TECH_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM ADULTTECH")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM ADULTTECH WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#TOURISM AND TRAVEL
def ADULT_TRAVEL_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM ADULTTRAVEL")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM ADULTTRAVEL WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#LITERATURE
def ADULT_LITERATURE_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM ADULTLIT")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM ADULTLIT WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)


#GENERAL KNOWLEDGE
def ADULT_GK_QUIZ():
    print("Welcome to Quiz portal")
    cur.execute("SELECT * FROM ADULTGK")
    data = cur.fetchall()
    rc = cur.rowcount
    c = 1
    score = 0
    for i in range(0, len(data)):
        cur.execute("SELECT * FROM ADULTGK WHERE SNO=%s", (data[i][0],))
        ques = cur.fetchone()
        print("Q.", c, ": ", ques[1], "\nA.", ques[2], "\nB.", ques[3], "\nC.", ques[4], "\nD.", ques[5])
        c += 1
        ans = None
        while ans is None:
            choice = input("Answer (A, B, C, D): ")
            if choice.upper() == 'A':
                ans = ques[2]
            elif choice.upper() == 'B':
                ans = ques[3]
            elif choice.upper() == 'C':
                ans = ques[4]
            elif choice.upper() == 'D':
                ans = ques[5]
            else:
                print("Kindly select A, B, C, D as option only")
        if ans == ques[6]:
            print("Correct")
            score += 1
        else:
            print("Incorrect.. Correct answer is:", ques[6])
    print("Quiz has ended !! Your final score is:", score)



#__main__
Home()
