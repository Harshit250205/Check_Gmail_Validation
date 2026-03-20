while True:
    email = input("Enter your email: ")
    k,j,d = 0,0,0
    if len(email) >= 6: 
      if email[0].isalpha():
        if ("@"in email) and (email.count("@") == 1):
            if (email[-4]== ".") or (email[-3]=="."):
                for i in email:
                    if i.isspace():
                        k=1
                    elif i.isalpha():
                       if i.isupper():
                        j=1
                    elif i.isdigit():
                        continue    
                    elif i in ("_",".","@"):    
                        continue
                    else:
                       d=1

                if(k==1) or (j==1)or (d==1):
                 print("Wrong Email....!")  # if the email contains any whitespace, uppercase letters, or special characters other than "_", ".", and "@", it is considered invalid
                else:
                    print("Valid Email....!")   # if the email passes all the checks, it is considered valid


            else:
              print("Wrong Email....!") # if the email does not end with a dot followed by 3 or 4 characters, it is considered invalid

        else:
            print("Wrong Email....!")   # if the email does not contain "@" or contains more than one "@", it is considered invalid
    
      else:
            print("Wrong Email....!")   # if the first character of the email is not an alphabet, it is considered invalid

    else:
      print("Wrong Email....!")     # if the length of the email is less than 6 characters, it is considered invalid

# Exit option
    ch = input("Check another email? (y/n): ")      # if you want to check another email, press 'y' or 'Y', otherwise press 'n' or 'N'
    if ch.lower() != 'y':
        print("Program Ended.")
        break
   
