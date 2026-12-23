tc={"id":"TC-LOGIN-02","expected":"Incorrect Password","priority":1}
print(tc["id"])
tc["status"]="PASS"
print(tc.keys())
print(tc.get("owner","unassigned"))
print(tc.keys())

planned={"TC-01","TC-02","TC-03","TC-04"}
executed={"TC-01","TC-03","TC-03"}
print(executed)
print(planned-executed)
print(len(executed)/len(planned))


test_cases={
   " TC_ID	":"TC_001",
   " REQ_ID	":"REQ_01",
   " TITLE	":"Verify login with valid username and password",
   " PRECONDITION":"User is registered and is on the login page",
   "Expected_Result":"User should be authenticated and redirected to the home/dashboard page.",
   "Actual_Result":"search bar is visible"
}

for key in test_cases:
  print(key,":",test_cases.get(key))

test_cases["status"]="pass"
print(test_cases)


age=int(input("enter age"))
if age<18:
  print("below")
elif age>=18 and age<=60:
  print("valid")
else:
  print("above")


tc_dict_list=[
  {
  "TC_ID":"TC_001",
  "Requirement":"REQ_001",
  "title":"verify that search bar is visible",
  "preconditions":"product  details page is opened",
  "expected result":"search bar is visible",
  "actual result":"search bar is visible",
  "priority":1
   },
   {
    "TC_ID":"TC_002",
    "Requirement":"REQ_001",
    "title":"verify that search bar is visible",
    "preconditions":"product  details page is opened",
    "expected result":"search bar is visible",
    "actual result":"search bar is visible",
    "priority":2
     },
    {
     "TC_ID":"TC_003",
     "Requirement":"REQ_001",
     "title":"verify that search bar is visible",
     "preconditions":"product  details page is opened",
     "expected result":"search bar is visible",
     "actual result":"search bar is visible",
     "priority":3
    }  
]
for dict in tc_dict_list:
  if dict.get("priority")==1:
    print(dict)

