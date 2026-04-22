# 1.Boş bir set yarat və tipini çap et.
sett=set()
print(type(sett))


# 2.Bir neçə elementli set yarat (rəqəm və string qarışığı).
set={"Sevgi", 20, "Bayramli"}
print(set)


# 3.Set-də duplicate elementlərin necə silindiyini göstər.
set={"Sevgi", 20, "Bayramli",20, "Salam"}
print(set)


# 4.len() ilə set-in ölçüsünü tap. 
set={"Sevgi", 20, "Bayramli",20, "Salam"}
print(len(set))


# 5.Set mutable-dirmi yoxsa immutable? Kod nümunəsi ilə göstər. 
# Mutabledir
set={"Sevgi", 20, "Bayramli",20, "Salam"}
set.add("HI")
print(set)



# 6.Set-də bir elementin olub olmadığını yoxla (in).
set={"Sevgi", 20, "Bayramli",20, "Salam"}
print("Sevgi" in set)



# 7.Set-də index ilə elementə müraciət mümkündürmü? Açıqla. 
set={"Sevgi", 20, "Bayramli",20, "Salam"}
print(set[0])
# Setler sirasiz olur deye index i desteklemir




# 8.For loop ilə bütün elementləri çap et.
set={"Sevgi", 20, "Bayramli",20, "Salam"}
for i in set:
    print(i)




# 9.Set comprehension ilə 1-dən 10-a qədər cüt ədədləri yarat
evens={x for x in range(1,11) if x%2==0}
print(evens)



# 10. Set comprehension ilə ədədlərin kvadratlarını yarat. 
a={x**2 for x in range(1,11)}
print(a)



# 11.add() ilə yeni element əlavə et. 
set={"Sevgi", 20, "Bayramli",20, "Salam"}
set.add("HI")
print(set)




# 12.update() ilə digər set-i əlavə et. 
set1={"Sevgi", 20, "Bayramli",20, "Salam"}
set2={"Fidan"}
set1.update(set2)
print(set1)





# 13.update() ilə list və tuple elementlərini əlavə et
set1={"Sevgi", 20, "Bayramli",20, "Salam"}
set1.update([1,2])
print(set1)



# 14.remove() ilə mövcud elementi sil.
set={"Sevgi", 20, "Bayramli",20, "Salam"}
set.remove(20)
print(set)




# 15.discard() ilə mövcud olmayan elementi silməyə çalış və xətanı yoxla. 
set={"Sevgi", 20, "Bayramli",20, "Salam"}
set.discard(24)
print(set)    #24 yoxdur, amma Error vermir




# 16.İki set-in kəsişməsini (intersection) tap. 
set1={"Sevgi", 20, "Bayramli",20, "Salam"}
set2={"Fidan", 21, "Bayramli", "BDU", "Salam"}
set=set1 & set2
print(set)





# 17.İki set-in birləşməsini (union) tap.
set1={"Sevgi", 20, "Bayramli",20, "Salam"}
set2={"Fidan", 21, "Bayramli", "BDU", "Salam"}
set=set1 | set2
print(set)





# 18.Set difference tap
print(set1-set2)



# 19. Symmetric difference ilə yalnız fərqli elementləri göstər. 
print(set1 ^ set2)


# 20.issubset() və issuperset() nümunəsi göstər.
set1 = {1, 2}
set2 = {1, 2, 3}
print(set1.issubset(set2))  
print(set2.issuperset(set1))



21.Duplicate elementləri olan listdən set yaradaraq unikal elementləri tap.?
listt=[1,2,4,3,78,1,45,3]
setList=set(listt)
print(setList)



# 22.Listdəki yalnız unique elementləri çap et (set istifadə
meyveler = ["alma","banan","alma","gilas","banan"]
unikal=set(meyveler)
print(unikal) 




# 23.Two sets-in disjoint olub olmadığını yoxla. 
set1 ={1, 2, 3}
set2 ={4, 5, 6}
set3={3, 4, 5}
print(set1.isdisjoint(set2)) 
print(set1.isdisjoint(set3)) 




# 24.Set-i frozenset-ə çevir və type() yoxla. 
set={"Sevgi", 20, "Bayramli",20, "Salam"}
froz=frozenset(set)
print(type(froz))    




# 25.Frozenset mutable-dirmi? Kodla göstər.
set={"Sevgi", 20, "Bayramli",20, "Salam"}
froz=frozenset(set)
froz.add("Myy")
print(froz)    
# CAVAB ____ XEYRR