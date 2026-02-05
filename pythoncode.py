print("this is new code")
num = {
    "name": ["dev", "thakur"],
    "age": 21,
    "city": "indore",
    "city": "mumbai",
    "city": "delhi"
}
print(num["name"])
print(num["age"])                   
print(num ["city"])        
num["phone"] = "1234567890"
print(num["phone"])
num["age"] = 22

print(num["age"]) 
print(num)
del num["city"]
print(num)    
for key in num:
    print(key, num[key])
for value in num.values():
    print(value)    
for key, value in num.items():
    print(key, value)           
print(num["name"][0])
num.pop("age")
print(num)
