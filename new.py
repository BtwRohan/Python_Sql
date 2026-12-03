
import json

food_Ratings = {
    "Organic Dog Food": 2,
    "Human Food": 10
}

json.dumps(food_Ratings)
print(food_Ratings)

rson = {
    "name": "Rohan",
    "isTail": True,
    "Hobbies": ["studying", "playing", "Driving"],
    "age": 20,
    "Address": {
        "RoomNO": 301,
        "Building": "Saraswati College",
        "Place": "Kharghar",
        "City": "Mumbai"
    },
    "Friends": {
        "Name": "Prachi",
        "Age": 20
    }
}

with open("hello_person.json", mode="w", encoding="utf-8") as writef:
    json.dump(rson, writef, indent=4)

print("JSON file created successfully!")
