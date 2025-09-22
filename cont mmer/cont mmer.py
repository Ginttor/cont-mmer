
p=[];c=[];m=[];mm=[]
with open("r.txt", "r",encoding='utf-8') as reg:
    r=reg.readlines()
    for i in r:
        if i.count(">"):p.append(i.replace("\n",""));c.append(0)
        if i.count("+") or i.count("-"):m.append(i.replace("\n",""))
x=0
while x<len(p):
    for e in m:
        if e.count(p[x].split(":")[0].replace(">","")):
            c[x]+=int(e.split(":")[0])
    mm.append(">>"+p[x].split(":")[0]+":"+str(c[x]))
    x+=1
for i in mm:print(i)
with open("resul.html", "w",encoding='utf-8') as file:
    mmm=""
    for i in mm:mmm+=i+"<br>"
    mmm+="+---------------+<br>"
    for i in p:mmm+=i+"<br>"
    for i in m:mmm+=i+"<br>"
    file.write(mmm)
        