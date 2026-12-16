name = input("Enter your real name: ") #Name
gadget= input("Enter your favourite gadget: ") #Gadget

#Storing of information about the agent
agent_number = 8
agent_speed_rating= 27.8
mission_count= 12
height= 172 #In centimeters
active_status= True

print(type(agent_number))
print(type(agent_speed_rating))
print(type(mission_count))
print(type(height))
print(type(active_status))

agent_number_text= str(agent_number)
agent_speed_rating_text= str(agent_speed_rating)
mission_count_text= str(mission_count)
height_text= str(height)
active_status_text= str(active_status)

secret_code= name[1:9:2]
print("SECRET AGENT BADGE\n")
print("Name of agent: " + name + " " + "Favourite gadget of agent: " + gadget + " " + "Agent number:" + agent_number_text + " " + "Agent speed rating: " + agent_speed_rating_text
      + " " + "Mission count" + mission_count_text + " " + "height: " + height_text + " " + "active status" + active_status_text + " " + "secret code name: " + secret_code)
