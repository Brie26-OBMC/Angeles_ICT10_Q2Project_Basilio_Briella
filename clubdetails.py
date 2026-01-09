from pyscript import document

def display(event=None):

    clubdetails = {
    "clubs": {"name": "Fencing Club", 
    "description": "Our fencing club welcomes all skill levels, offering expert coaching, a supportive community, and an exciting way to build confidence, fitness, and skill through the sport of fencing.",
     "time": "Friday, 1 PM",
     "location": "Gymnasium",
     "teacher": "Toni Fowler",
      "numberofstudents": "11"
        },
    "clubss": {
     "name": "Modeling Club",
     "description": "Our modeling club welcomes all experience levels, helping members build confidence, develop runway and posing skills, and express creativity in a supportive, fashion-focused community.",
     "time": "Wednesday, 2 PM",
       "location": "Hall Room",
     "teacher": "Catriona Gray",
      "numberofstudents": "0"
      },
    "clubsss": {
      "name": "Cooking Club",
   "description": "Our cooking club brings members together to learn new recipes, develop kitchen skills, and enjoy creating delicious food in a fun, collaborative environment.",
      "time": "Tuesday, 3 PM",
   "location": "Room 6767",
      "teacher": "Hanni Pham",
        "numberofstudents": "15"
        },
    "clubssss": {
      "name": "Sports Club",
      "description": "Our sports club promotes teamwork, fitness, and friendly competition while giving members the chance to stay active and try a variety of sports.",
      "time": "Tuesday, 9:00 PM",
  "location": "Anywhere",
      "teacher": "Jungkook",
        "numberofstudents": "19"
        },
    "clubsssss": {
      "name": "ICT Club",
  "description": "Our ICT club empowers students to explore technology, coding, and digital skills while working on creative projects in a supportive, innovative space.",
        "time": "Friday, 4:00 PM",
      "location": "Computer Room",
  "teacher": "Mr. BALAJADIA",
        "numberofstudents": "3"
        },
         "clubssssss": {
    "name": "Glee Club",
 "description": "Our glee club unites singers of all levels to build vocal skills, perform with confidence, and share the joy of music together.",
    "time": "Tues and Thurs, 2:30 PM",
 "location": "Music Room",
 "teacher": "Ms. Aguirre",
    "numberofstudents": "61"
        },

    }

    selection = document.querySelector("#clubavailable").value

    if selection in clubdetails:
        info = clubdetails[selection]

        details_list = [
            f"Description: {info['description']}",f"Meeting Time: {info['time']}",f"Location: {info['location']}",f"Club Moderator: {info['teacher']}",f"Number of Members: {info['numberofstudents']}"
        ]

        document.querySelector("#displayTitle").innerText = info["name"]
        document.querySelector("#displayContent").innerText = "\n".join(details_list)