from pathlib import Path
def Readfileandfolder():
  if folder_name != "":
     path = Path(folder_name)
  else:
    path = Path('')
  items=list(path.rglob('*'))
  for i, item in enumerate(items):
   if folder_name != "":
     print(f"{i+1} : {item.relative_to(path)}")
   else:
     print(f"{i+1} : {item}")

def Readfolder():
    print("Available folders in current directory:-")
    for item in Path('').iterdir():
        if item.is_dir():
            print(item)

def createfile():
    try:
        if folder_name != "":
            p_folder = Path(folder_name)
        else:
            p_folder = Path('')

        print("Where do you want to create the file?\n1. In this folder\n2. Switch to a subfolder")
        choice = input("Please tell your response: ").lower().replace(" ", "")

        if choice == "2" or choice == "switch" or choice == "subfolder" or choice=="switchtoafolder":
            print("Available folders:-")
            for item in p_folder.iterdir():
                if item.is_dir():
                    print(item.name)
            sub_folder = input("Which subfolder do you want to go into?: ")
            if sub_folder == "" or not ((p_folder / sub_folder).exists() and (p_folder / sub_folder).is_dir()):
                print("Sorry, that folder does not exist!")
                return
            p_folder = p_folder / sub_folder
        elif choice != "1" or choice != "inthisfolder" or choice!="inthis":
            print("Invalid response!")
            return

        print("These are the files and folders in this folder:-")
        for item in p_folder.iterdir():
            print(item.name)

        name=input("Please enter the name of the file you want to create: ")
        p = p_folder / name
        if not p.exists():
            fs=open(p, 'w')
            data=input("Please enter the data you want to write in the file: ")
            fs.write(data)
            fs.close()
            print(f"File {name} created successfully!")
        else:
            print(f"File {name} already exists!")
    except Exception as e:
        print(f"there is an eroor as {e}")

def choose_folder(action):
    if folder_name != "":
        p_folder = Path(folder_name)
    else:
        p_folder = Path('')

    while True:
        has_subfolder = False
        for item in p_folder.iterdir():
            if item.is_dir() and item.name != ".git":
                has_subfolder = True
        if has_subfolder == False:
            break

        print(f"Where do you want to {action} the file?\n1. In this folder\n2. Switch to a subfolder")
        choice = input("Please tell your response: ").lower().replace(" ", "")

        if choice == "1" or choice == "inthisfolder" or choice=="inthis":
            break
        elif choice == "2" or choice == "switch" or choice == "subfolder":
            print("Available folders:-")
            for item in p_folder.iterdir():
                if item.is_dir() and item.name != ".git":
                    print(item.name)
            sub_folder = input("Which subfolder do you want to go into?: ")
            if sub_folder == "" or not ((p_folder / sub_folder).exists() and (p_folder / sub_folder).is_dir()):
                print("Sorry, that folder does not exist!")
                return None
            p_folder = p_folder / sub_folder
        else:
            print("Invalid response!")
            return None

    return p_folder

def Read():
    try:
        p_folder = choose_folder("read")
        if p_folder == None:
            return

        print("These are the files and folders in this folder:-")
        for item in p_folder.iterdir():
            if item.name != ".git":
                print(item.name)

        read_file=input("Please enter the name of the file you want to read: ")
        p = p_folder / read_file
        if p.exists() and p.is_file():
            opeen=open(p, 'r')
            data=opeen.read()
            opeen.close()
            print(f"Data in the file {read_file} is:-\n{data}")
            print("File read successfully!")
        else:
            print(f"File {read_file} does not exist!")
    except Exception as e:
        print(f"there is an eroor as {e}")

def updating_a_file():
    try:
        p_folder = choose_folder("update")
        if p_folder == None:
            return

        print("These are the files and folders in this folder:-")
        for item in p_folder.iterdir():
            if item.name != ".git":
                print(item.name)

        name=input("Please enter the name of the file you want to update: ")
        p = p_folder / name
        if p.exists() and p.is_file():
            print("What do u want to update:\n1. Changing the name of your file :-\n2. overwritting the data of your file\n3. Appending some data in your file")
            response=input("Please tell your response:").lower().replace(" ","")
        
            if response=="1" or  response=="create" or  response=="createafile" or  response=="changingthenameofyourfile":
             name2=input("What is the name which you want to keep for your new file")
             p2 = p_folder / name2
             p.rename(p2)
             print("Name updated successfully")


            elif response=="2" or  response=="overwrite" or  response=="overwrittingafile" or  response=="overwrittingthedataofyourfile" or response=="overwritting":
               over_write=input("Please tell what do you want to overwrite with")
               data2=open(p,'w')
               data2.write(over_write)
               data2.close()
               print("overwritting successfull")
       

            elif response=="3" or  response=="append" or  response=="appendingsomedata" or  response=="appendingsomedatainyourfile" or response=="appending" or response=="appendingdata":
               appending=input("Please tell what do you want to append with")
               data2=open(p,'a')
               data2.write(" "+ appending)
               data2.close()
               print("appending successful")
            else:
               print("Invalid option selected")
        else:
            print("Sorry something went wrong")
    except Exception as err:
        print("Sorry an error occured as",err)
        
def deleting_a_file():
    try:
        p_folder = choose_folder("delete")
        if p_folder == None:
            return

        print("These are the files and folders in this folder:-")
        for item in p_folder.iterdir():
            if item.name != ".git":
                print(item.name)

        name=input("Which file do you want to delete: ")
        p = p_folder / name
        if p.exists() and p.is_file():
            p.unlink()
            print("file removed successful")
        else:
            print("No such file exists")
    except Exception as err:
        print("Sorry an error occured as ",err)


print("Available folders in current directory:-")
for item in Path('').iterdir():
    if item.is_dir():
        print(item)

folder_name = input("Which folder do you want to go into? (press Enter for current folder): ")

if folder_name != "" and not (Path(folder_name).exists() and Path(folder_name).is_dir()):
    print("Sorry, that folder does not exist!")
else:
    print("What do you want to do:-\n1. Create a file\n2. Read a file\n3. Update a file\n4. Delete a file?")
    t=input("Please tell your response: ").lower().replace(" ", "")
    print(t)

    if t=="createafile" or t=="1"or t=="create":
        createfile()

    if t=="readafile" or t=="2"or t=="read":
        Read()

    if t=="updateafile" or t=="3"or t=="update":
        updating_a_file()

    if t=="deleteafile" or t=="4"or t=="delete":
        deleting_a_file()