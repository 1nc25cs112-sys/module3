'''def printpicnic(itemDict,LW,RW):                         #fun declaration
    print('PICNIC ITEMS'.center(LW+RW,'-'))              #fun definition
    for k,v in itemDict.items():
        print(k.ljust(LW,'.')+str(v).rjust(RW))
picnicItems={'sandwiches':4,'apples':12,'cups':4,'cookies':8000}
printpicnic(picnicItems,12,5)                            #fun call
printpicnic(picnicItems,20,6)  '''                          #fun call


my_dict={'a':1,'b':2}
for key,value in my_dict.items():
    print(key,value)