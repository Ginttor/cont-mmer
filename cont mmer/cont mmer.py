
c=[];mm=[]
with open("r.txt", "r",encoding='utf-8') as reg:
    r=reg.readlines()
    x=0
    while x<len(r):
        if r[x].count(">"):
            c.append(0)
            y=x+1
            while y<len(r):
                if r[y].count(">"):break
                if r[y].count("-") or r[y].count("+"):
                	c[len(c)-1]+=int(r[y].split(":")[0])
                y+=1
            mm.append(">>"+r[x].replace("\n","").split(":")[0]+"  :  "+str(c[len(c)-1]))
        x+=1
for i in mm:print(i)
with open("resul.txt", "w",encoding='utf-8') as file:
    mmm=""
    for i in mm:
        mmm+=i+"\n"
    file.write(mmm)
        