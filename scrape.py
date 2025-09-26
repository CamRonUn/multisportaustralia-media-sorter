import requests
from bs4 import BeautifulSoup
import pandas as pd
import pathlib




## input pages, initalise html and open document to write to 
def scrape(eventurl, pn):
    folders= {}
    for page in range(pn):
        df = pd.read_html(f"{eventurl}/events/1?page={page}")
        dicts = df[0].to_dict()
        people = dicts.get("Name")
        for i in range(len(people)):
            person = people[i].split()
            fName = person[0]
            lName = person[1]
            number = person[2].strip("()#")
            folders[number] = f"{fName} {lName}"
    return folders

# writes mkdir commands to bash.txt file formated number_name
def createfolders(dict):
    with open("bash.txt", "w") as bash:
        for number, name in dict.items():
            name = "_".join(name.split())
            bash.write(f"mkdir \"{number}_{name}\" \n")

# wrties mv commands to move.txt. moves files that start with the race number to the corresponding athlete folder with the same number
def moveFiles(Path):
    photos_folder = pathlib.Path(Path)
    folders = [f.name for f in photos_folder.iterdir() if f.is_dir()]
    images = [f.name for f in photos_folder.iterdir() if f.is_file()]
    with open("move.txt", "w") as move:
        for image in images:
            imageName = image.split()
            imageName = imageName[0].split("_")
            imageName = imageName[0].split(" ")
            imageName = imageName[0].split(".")
            imageName = imageName[0].split(",") #gets the athlere number from file
            for folder in folders:
              folderName = folder.strip()
              folderName = folderName.split("_") 
              if imageName[0] == folderName[0]:
                  move.write(f"mv '{image}' \"{folder}\"\n")

# deletes folders that arnt used in move.txt but exist in bash.txt 
def deleteempty():
    with open("move.txt", "r") as move:
        with open("deleteempty.txt", "w") as delete:
            with open("bash.txt", "r") as files:
                movelines = move.readlines()
                fileslines = files.readlines()
                usedFiles = set()
                for ml in movelines:
                    movefile = ml.split("\"")
                    movefile = movefile[1] 
                    usedFiles.add(movefile.strip())


                for allfiles in fileslines:
                    allfiles = allfiles.split("\"")[1].strip()
                    if allfiles not in usedFiles:
                        delete.write(f"rm -r \"{allfiles}\" \n")
                        




                        
deleteempty()