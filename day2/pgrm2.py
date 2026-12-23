tc=[
   {
     "id":"admin",
     "pass":"admin123"
   },
   {
     "id":"sravs",
     "pass":"admin123"
   },
   {
     "id":"admin",
     "pass":"123"
   },
   {
     "id":"aishu",
     "pass":"padma"
   }
]
for dict in tc:
  if dict["id"]=="admin" and dict["pass"]=="admin123":
    print("pass")
  else:
    print("fail")