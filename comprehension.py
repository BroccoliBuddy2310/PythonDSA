# Example(1):
# mobiles=[15000, 75000, 25000, 20000, 15000]
# myCart=[mobile if mobile<=15000 else "" for mobile in mobiles]

# # for mobile in mobiles:
# #     if mobile<=15000:
# #         myCart.append(mobile)
# #     else:
# #         myCart.append("")

# print("Mobiles", mobiles)
# print("My cart", myCart)


# # Example(2):
# emails=["sathwik@gmail.com", "het@gmail.com", "keval@gmail.com", "samarth@yahoo.com"]
# domains=set()

# for email in emails:
#     domains.add(email.split("@")[1])

# print("Final domains are:", domains)

# Example(3)

marks=[50,67,34,80,90,79,33,57,69,90]
myResult=[mark if mark>=60 else "Average" for mark in marks]

print("Marks", marks)
print("Result", myResult)