from apiHelp import getDataFromAPI
from pandaHelp import data_frame_maker
import os

getDataFromAPI('https://radsdewndomuser.me/api/')


userData = []

for i in range(10):
    userData.append(getDataFromAPI('https://randomuser.me/api/')["results"][0])

name = []

for i in userData:
    name.append(str(i["name"]["title"]) + " " + str(i["name"]["first"]) + " " + str(i["name"]["last"]))

gender = []

for i in userData:
    gender.append(i["gender"])

email = []

for i in userData:
    email.append(i["email"])


df = data_frame_maker(name, gender, email)



print(df)


os.makedirs("output", exist_ok=True)
df.to_excel("output/userData.xlsx", index=False)