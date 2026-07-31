 
filehandler = open("test-file.txt")
content = filehandler.read()
print(len(content))
print(content[:15])
i = 0
filehandler.seek(0)
for line in filehandler:
    i += 1
    print(i)
    print(line)

#filehandler.seek(0)
content = filehandler.read()
print(len(content))
print(content[:15])
filehandler.close()