# 26.Boş dictionary yarat və type() yoxla. 
dic={}
print(type(dic))



# 27.Dictionary-ə 3 açar-dəyər (key-value) cütü əlavə et.
user={
    "Ad": "Sevgi" ,
    "Soyad": "Bayramli",
    "Yas" : 20
}
print(user)




# 28.Dictionary-də duplicate açar əlavə etməyə çalış — nə baş verir? 
user={
    "Ad": "Sevgi" ,
    "Soyad": "Bayramli",
    "Yas" : 20,
    "Ad": "Fidan"
}
print(user)
Sonuncu yazilan goturulur





# 29.len() ilə dictionary ölçüsünü tap
user={
    "Ad": "Sevgi" ,
    "Soyad": "Bayramli",
    "Yas" : 20
}
print(len(user))




# 30.Dictionary mutable-dirmi? Kod nümunəsi göstər.
user={
    "Ad": "Sevgi" ,
    "Soyad": "Bayramli",
    "Yas" : 20
}
user["Yas"]=39
print(user)




# 31.Mövcud açara görə dəyəri çap et.
print(user["Ad"])



# 32.get() ilə açara görə dəyər götür, default dəyəri təyin et.
print(user.get("is", "Yoxdur"))



# 33. Keys() və values() ilə bütün açar və dəyərləri çap et.
print(user.keys())
print(user.values())




# 34.tems() ilə açar-dəyər cütlərini çap et. 
print(user.items())



# 35.in operator ilə açarın olub olmadığını yoxla.
print("Ad" in user  )




# 36.update() ilə digər dictionary-i əlavə et.
education={
    "Uni" : "ADNSU",
    "kurs": 3
}
user.update(education)
print(user)




# 37.pop() ilə açarı sil və dəyəri qaytar
delet= user.pop("Ad")
print(delet)





# 38.popitem() ilə sonuncu əlavə olunan açar-dəyəri çıxar.
add= user.popitem()
print(add)



# 39.setdefault() ilə açar yoxdursa dəyər əlavə et.
add= user.setdefault("Ata", "Dilqem") 
print(add)




# 40.clear() ilə dictionary-ni boşalt. 
user.clear()
print(user)




# 41.Nested dictionary yarat (iki səviyyəli)
users={
    "user1": {"AD" : "Sevgi", "Soyad": "Bayramli"},
    "user2": {"AD" : "Yusif", "Soyad": "Bayramzade"}
}


# 42.Nested dictionary-dən dəyər çıxart.
print(users["user1"]["AD"])




# 43.Dictionary comprehension ilə kvadrat cütlərini yarat (1-5)
square={x: x**2 for x in range(1, 6)}
print(square)


# 44.Dictionary comprehension ilə yalnız cüt açarları daxil et. 
even= {x: x**2 for x in range(1, 11) if x % 2==0}


# 45.Dictionary-də maksimum və minimum dəyəri tap (values)
price={"kitab": 10, "Qelem": 3, "defter":7}
print(min(price.values()))
print(max(price.values()))



# 46.Dictionary açarlarını set-ə çevir
education={
    "Uni" : "ADNSU",
    "kurs": 3,
    "il":3
}
sett=set(education)
print(sett)




# 47.Dictionary-də dəyərlərin unikal setini tap. 
sett=set(education)
print(sett)


# 48.Dictionary-dən yalnız müəyyən açarlar üzrə yeni dict yarat. 
# 49.Two dictionaries-i birləşdir (update və ya **).
users.update(education)
print(users)




# 50.Dictionary-də açarın olub olmadığını yoxla, yoxdursa əlavə et. 
if "AD" not in users:
    users["ad"] = "Amil"