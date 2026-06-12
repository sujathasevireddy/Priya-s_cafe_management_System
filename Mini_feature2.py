internship = str(input("Enter where you joined for internship:"))
batch = str(input("Enter your batch type:"))
if internship == "Algonex":
          print("Welcome to Algonex")
          course = input("Enter your course:")
          if course == "Python":
                    print("Selected course is python")
          elif batch == "SPARK":
                    print("You're a top developer")
          else:
                    print("Taken course is", course)
                    
else: 
          print("You joined at", internship)