

txt="++++++++++[>+++++++>++++++++++>+++>+<<<<-]>++.>+.+++++++..+++.>++.<<+++++++++++++++.>.+++.------.--------.>+.>."

ruban = {}

pointeur = 0 #position du pointeur

def access(i):
    global ruban
    global pointeur
    return ruban.get(i,0)

def pointerD():
    global ruban
    global pointeur
    pointeur = pointeur + 1

def pointerG():
    global ruban
    global pointeur
    pointeur = pointeur - 1

def printer():
    global ruban
    global pointeur
    print(chr(access(pointeur)))

def inputer():
    global ruban
    global pointeur
    ruban[pointeur]=input('?')

def moins():
    global ruban
    global pointeur
    ruban[pointeur]=access(pointeur)-1
    if ruban[pointeur]==-1:
        ruban[pointeur]=255

def plus():
    global ruban
    global pointeur
    ruban[pointeur]=access(pointeur)+1
    if ruban[pointeur]==256:
        ruban[pointeur]=0

def boucle():
    pass



def exe(script):
    global ruban
    global pointeur
    lettre = script[0]
    i=0
    while i!=len(script):
        #print(ruban)
        lettre=script[i]

        if lettre == ">":
            pointerD()
        if lettre == "<":
            pointerG()
        if lettre == ".":
            printer()
        if lettre == ",":
            inputer()
        if lettre == "+":
            plus()
        if lettre == "-":
            moins()
        if lettre == "[":
            lst=[]
            x=i
            tmp2=0
            while True:
                lst.append(script[x])
                if script[x]=="[":
                    tmp2+=1
                if script[x]=="]":
                    tmp2-=1
                x+=1
                if tmp2==0:
                    break

            while access(pointeur) != 0:
                
                
                tmp="".join(lst)
                exe(tmp[1:len(tmp)-1])
            i=x-1

            #lettre = boucle(i, script)
        if lettre == "]":
            print("Pas normal")

        
        i+=1

if __name__ == "__main__" :
    exe(txt)