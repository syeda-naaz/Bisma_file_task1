# 1A. write to file using "w"
file=open("student_info.txt","w")

file.write("C12\n")
file.write("C23\n")
file.write("C44\n")

file.close()

# 1B. Append using "a"
file=open("student_info.txt","a")

file.write("C55\n")
file.write("C66\n")
file.write("C77\n")
file.write("C88\n")

file.close()

#1C. Read and Print

file=open("student_info.txt","r")

for line in file:
    print(line.strip())

file.close()
