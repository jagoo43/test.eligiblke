attendance=int(input('Please enter your attendance'))
medicalcause=input("please tell if u had a medicial condion or not if yes write Y if no write N")
if medicalcause=="Y":
 print('you are eligible to take the test')
else:
 if (attendance>75):
  print('you are eligible to take the test')
 else:
  print('you are not eligible to take the test')




