myarray = []
class Student :
    def __init__(self):
        self.id=0
        self.name=""
        self.age =0
        self.gender=""

    def Input(self):
        self.id = int(input("Enter ID :"))
        self.name =str(input("Enter name : "))
        self.age = int(input("Enter age : "))
        self.gender = str(input("Enter gender : "))
        myarray.append(self)


    def Output(self):
        for   mydata  in myarray :
            print(f"""
            id ==> {mydata.id}
            Name : {mydata.name}
            Age : {mydata.age}
            gender:{mydata.gender}

""")
            
    def Search (self):
        found = False
        search_value = str(input("Enter value to search ( id / name ) :")) 
        if search_value.isdigit():
            myid = int(search_value)
            for mydata in myarray :
                if myid== mydata.id :
                 found =True
                 print(f"""
                id ==> {mydata.id}
                Name : {mydata.name}
                Age : {mydata.age}
                gender:{mydata.gender}

    """)
                 
        for mydata in myarray :
            if mydata.name == search_value :
                found=True
                print(f"""
                id ==> {mydata.id}
                Name : {mydata.name}
                Age : {mydata.age}
                gender:{mydata.gender}

    """)                 
        if found==False :
            print("Search student not found !")         
    
    def Update(self):
        found = False
        search_value = int(input("Enter id to update : "))
        for mydata in myarray :
            if search_value== mydata.id:
                found =True
                mydata.id = int(input("Enter new id : "))
                mydata.name = str(input("Enter new name : "))
                mydata.age = int (input("Enter new age : "))
                mydata.gender = str(input("Enter new gender : "))
                print("update success !")

        if found ==False:
            print("can not update id = ",search_value)


    def delete (self):
        search_value = int(input("Enter id to delete : "))
        for mydata in myarray :
            if search_value==mydata.id :
                myarray.remove(mydata)








        

while True:
    stu = Student()
    print("""
                1.Input
                2.Output
                3.Search 
                4.Update
                5.Delete
                6.Exit
    """)

    option = int(input("Enter Option (1-6) :"))
    if option==1 :
        print("="*50)
        print(" "*20,"I N P U T")
        print("="*50)
        stu.Input()
        
    elif option ==2 :
        print("="*50)
        print(" "*20,"O U T P U T")
        print("="*50)
        stu.Output()
    elif option ==3 :
        print("="*50)
        print(" "*20,"S E A R C H")
        print("="*50)
        stu.Search()
    elif option ==4 :
        print("="*50)
        print(" "*20,"U P D A T E")
        print("="*50)
        stu.Update()
    elif option ==5 :
        print("="*50)
        print(" "*20,"D E L E T E")
        print("="*50)
        stu.delete()




   






