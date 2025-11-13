USERNAME = "sandile@123"
PASSWORD = "12345678"



for i in range(3):

  username = input("enter username: ")
  password = input("enter password: ")

  if username == USERNAME and password == PASSWORD:
    print("Correct Username and Password")
    break  # exit loop 
  else:
    print("enter correct username or password")
else:
  print("Many attempts")