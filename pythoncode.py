print("this is new code")
ballu = {
    "name": ["dev", "thakur"],
    "age": 21,
    "city": "indore",
    "city": "mumbai",
    "city": "delhi"
}
print(ballu["name"])
print(ballu["age"])                   
print(ballu ["city"])        
ballu["phone"] = "1234567890"
print(ballu["phone"])
ballu["age"] = 22

print(ballu["age"]) 
print(ballu)
del ballu["city"]
print(ballu)    
for key in ballu:
    print(key, ballu[key])
for value in ballu.values():
    print(value)    
for key, value in ballu.items():
    print(key, value)           
print(ballu["name"][0])
ballu.pop("age")
print(ballu)
