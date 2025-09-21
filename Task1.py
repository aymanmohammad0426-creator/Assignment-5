dict = {'Alice':100,'Santosh':50,'Ayman':70,'Manoj':30}
a = input('Enter the name of student: ')
a = a.capitalize()
if a in dict:
        print("{}'s marks: {}".format(a,dict[a]))
else:
    print(dict.get(a , "Student not found"))