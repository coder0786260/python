name = input("Enter your real name: ")
gadget = input("Enter your favourite gadget: ")

agent_number = 7
speed_rating = 9.5
mission_count = 15
height = 1.85
is_active = True

print("name:", name, "-> type:", type(name) )
print("gadget:", gadget, "-> type:", type(gadget) )
print("agent_number:", agent_number, "-> type:", type(agent_number) )
print("speed_rating:", speed_rating, "-> type:", type(speed_rating) )
print("mission_count:", mission_count, "-> type:", type(mission_count) )
print("height:", height, "-> type:", type(height) )
print("is_active:", is_active, "-> type:", type(is_active) )

agent_number_text = str(agent_number)
mission_count_text = str(mission_count)
speed_rating_text = str(speed_rating)
status_text = str(is_active)

print("agent number as text:", agent_number_text, "-> type:", type(agent_number_text) )
print("mission count as text:", mission_count_text, "-> type:", type(mission_count_text) )
print("speed rating as text:", speed_rating_text, "-> type:", type(speed_rating_text) )
print("status as text:", status_text, "-> type:", type(status_text) )

first_three = name[0:3]
last_letter = name[-1]
codename = first_three + last_letter
print("first three letters of name:", first_three)
print("last letter of name:", last_letter)
print("secret codename:", codename)
reversed_gadget = gadget[::-1]
print("reversed gadget name:", reversed_gadget)

badge_line_1 = "AGENT " + codename.upper()
badge_line_2 = "ID: " + agent_number_text +  " | MISSIONS :" + mission_count_text
badge_line_3 = "SPEED RATING: " + speed_rating_text + " | ACTIVE: " + status_text
badge_line_4 = "SECRET GADGET CODE: " + reversed_gadget.upper()

print("")
print(" =====SECRET AGENT BADGE=====")
print(badge_line_1)
print(badge_line_2)
print(badge_line_3)
print(badge_line_4)
print(" =============================")