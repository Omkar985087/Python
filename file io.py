f=open('myfile.txt','w')
f.write('hello world')
f.close()

f=open('myfile2.txt','r')
text=f.read()
print(text)
f.close()