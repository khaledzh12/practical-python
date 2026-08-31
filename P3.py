num = 10
text = "Hellow"
items = [1, 2, 3]
user = {"name": "khalid", "active": True}

sum_result = num + 10
concat_text = text + "there"
combined_list = items + [4, 5]

repeat_text = text * 3
repeat_list = items * 2

lenth_text = len(text)
lenth_list = len(items)
lenth_dict = len(user)

is_in_list = 2 in items
is_in_text = "H" in text
is_in_dict = "name" in user

for item in items:
    print("Item:", item)
