import requests

url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

data = {
    "UCID": "dg232",
    "first_name": "Disha",
    "last_name": "Gelani",
    "github_username": "dishagelani20",   
    "discord_username": "dishag75",     
    "favorite_cartoon": "Phineas and Ferb",
    "favorite_language": "Python and C",
    "movie_or_game_or_book": "Atomic Habits",
    "section": "101"
}

try:
    response = requests.post(url, json=data)
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)
except Exception as e:
    print("An error occurred:", e)
