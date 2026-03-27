#first import the random module
import random

#make list of subject 
subjects= ["Shahrukh Khan",
          "Amir Khan",
          "Salman Khan",
          "Nirmala Sitharaman",
          "A Mumbai Cat",
          "Prime Minister Modi",
          "Auto Rickshaw Driver from Delhi"]

actions= [
    " launches",
    " cancels",
    " dances with",
    " eats",
    " declare war on",
    " celebrates"
]
places_or_things= [
  " at Red Fort",
  " in Mumbai Local Train",
  " a plate of samosa",
  " inside parliament",
  " at Ganga Ghat",
 " during IPL match",
 " at India Gate"
 ]

#start the headline generation loop
while True:
    subject=random.choice(subjects)
    action=random.choice(actions)
    places_or_thing=random.choice(places_or_things)
     
    headline=f"Breaking News:{subject}{ action}{ places_or_thing}"
    print("\n"+headline)

    user_input=input("\nDo you want another headline? (yes/no)").strip()
    if user_input=="no":
        break

#print goodbye message
print("\nThank You")

