##a = int(input())
##m = 0
##n = float('+INF')
##eded = 0
##while a > 0:
##    if a % 10 > m:
##        m = a % 10
##    if a % 10 < n:
##        n = a % 10
##    a = a // 10
##c = 0
##if m != n:
##    if m != 9:
##        eded = 100*9 + 10*m + n
##    else:
##          if n == 8:
##              eded = 100*m + n*10 + n - 1
##          else:
##           eded = 100*m + 10*8 + n
##else:
##    if m == 9:
##        eded = m*100 + (m-1)*10 + (m-2)
##    else:
##     if m < 8:
##        eded = 9*100 + 8*10 + m
##     else:
##        eded = 9 *100 + m*10 + (m-1)
##print(eded)
        
##listt =[12,13,424,'1241',-12]
##for i in listt:
##    if 0<= int(i) <= float('+inf') and i == int(i):
##        print(i)
##    
##listt =[12,13,424,'1241','ayhgad',-12]
##for i in listt:
##    a = str(i)
##    if len(a) * 2 != len(str(i*2)):
##        if i > 0:
##         print(i)
##a = [int(x) for x in input().split()]
##mus = []
##geri = []
##for i in a:
##    if i > 0:
##        mus += [i]
##    else:
##        geri += [i]
##for i in range(len(mus)):
##    minn = i
##    for j in range(i+1,len(mus)):
##        if mus[j] > mus[minn]:
##            minn = j
##    if i != minn:
##        mus[i],mus[minn] = mus[minn],mus[i]
##for s in range(len(geri)):
##    minnn = s
##    for z in range(s+1,len(geri)):
##        if geri[z] < geri[minnn]:
##            minnn = z
##    if s != minnn:
##        geri[s],geri[minnn] = geri[minnn],geri[s]
##        
##            
##print(mus+geri,mus,geri)
##listt= []
##for i in range(5):
##    a = input('boyuk olmaz!!!!!!!!!!!!!!!!!!:')
##    c =''
##    for z in a:
##        if 'a'<=z<='z':
##            c += z
##    listt += [c]
##print(listt)
##for q in range(len(listt)):
##   minn = i
##   for w in range(q+1,len(listt)):
##        if ord(listt[w][0]) < ord(listt[minn][0]):
##            minn = w
##   if q != minn:
##        listt[q],listt[minn] = listt[minn],listt[q]
##print(listt)
##a1 = []
##def lenn(i):
##    k = 0
##    while i > 0:
##        i = i //10
##        k += 1
##    return k
##def quicks(a):
##     if len(a) <= 1:
##         return a
##     p = a[len(a)//2]
##     l = [x for x in a if x < p]
##     m = [x for x in a if x == p]
##     r = [x for x in a if x > p]
##     return quicks(l) + m + quicks(r)
##
##a = [int(x) for x in input().split()]
##for i in a:
##    a1 += [ i*10 + 5 + 10**(lenn(i)+1)*5]
##print(quicks(a1))
#1
##import random
##a = [random.randint(0,5) for i in range(5)]
##x = int(input())
##k = 0
##for i in a:
##    if i == x:
##        print(k)
##    k += 1
#2
##import random
##def cem(a):
##    s = 0
##    while a > 0:
##      s += a % 10
##      a = a // 10
##    return s
##a = [random.randint(0,1000) for i in range(5)]
##for i in range(len(a)):
##    mi = i
##    for j in range(1 + i,len(a)):
##        if cem(a[j]) > cem(a[i]):
##            mi = j
##    if mi != i
##      a[i],a[mi] = a[mi],a[i]
##print(a)
#3
#4
##siy = []
##a = input()
##while a != ' ':
##    siy += [a]
##    a = input()
##    
##for n in range(len(siy)):
##    mi = n
##    for j in range(1 + n,len(siy)):
##        if ord(siy[n][4]) > ord(siy[j][4]):
##            mi = j
##    if mi != n:
##        siy[n],siy[mi] = siy[mi],siy[n]
##print(siy)
#5
##import random
##a = [random.randint(-100,100) for i in range(10)]
##for i in range(len(a)):
##    mi = i
##    for j in range(1+i,len(a)):
##        if a[j] > a[mi]:
##            mi = j
##    if mi != i:
##        a[i],a[mi] = a[mi],a[i]
##print(a)
##for o in range(len(a)//2):
##    ni = o
##    for p in range(o +1,len(a)//2):
##        if a[p] < a [ni]:
##            ni = p
##    if ni != o:
##        a[ni],a[o] = a[o],a[ni]
##for w in range(len(a)//2,len(a)):
##    bi = w
##    for e in range(w+1,len(a)):
##        if a[bi] > a[e]:
##            bi = e
##    if bi != w:
##        a[bi],a[w] = a[w],a[bi]
##print(a)
#6
#7


        
    
















        

































        
    
