with open("test-file.txt") as filehandler:
    content = filehandler.read()
    print(len(content))

    i = 0
    filehandler.seek(0)
    for line in filehandler:
     i += 1
    #  if line.strip() == "":
    #     continue
     print("Line "+str(i)+": "+line.strip())
    