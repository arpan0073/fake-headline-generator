# Fake News Headline Generator
# Generates random satirical headlines using Python
import random 

Subjects=["Srk","Virat Kohli","Arpan Das","A group of gen z","A kolkata woman","Pm modi"]

Verbs=["launches","dances with","eats","cancels","declares war on","orders","celebrates"]

Places_or_things=["at Red fort","in Mumbai local train","at Ganga ghat","inside parliament","at india gate","a plate of samosa"]

while True:
    subject=random.choice(Subjects)
    action=random.choice(Verbs)
    place_or_thing=random.choice(Places_or_things)

    headline=f"BREAKING NEWS:{subject} {action} {place_or_thing}"
    print("\n"+ headline) 
    
    user_input=input("\nDo you want another headline? (yes/no)").strip()
    if user_input=="no":
       break 


print=("\nThanks for using fake news generator")    