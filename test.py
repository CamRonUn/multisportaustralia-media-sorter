## tells you how many files should be deleted
with open("bash.txt", "r") as bash:
    with open("move.txt", "r") as move:
        usednums = set()
        for files in bash:
            allfiles = files.split("\"")[1]
            allnumbers = allfiles.split("_")[0]
            usednums.add(allnumbers)
        movednumbers = set()
        for files in move:
            files = files.split("\"")[1]
            files = files.split("_")[0]
            movednumbers.add(files)
        for used in movednumbers: 
            usednums.remove(used)
        print(len(usednums))

