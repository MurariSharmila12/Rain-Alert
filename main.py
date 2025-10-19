import requests
from twilio.rest import Client

OWM_Endpoint="https://api.openweathermap.org/data/2.5/forecast"
api_key="d8fd78228141064af418b24cde04362d"
account_sid="AC2e904d1cba6241163214200b439ec90a"
auth_token="21e80bb27bbe0222063714775ef7567a"
your_verified_number="+918096255240"

weather_params = {
    "lat":16.475950,
    "lon":80.706947,
    "appid":api_key,
}
response=requests.get(OWM_Endpoint,params=weather_params)
response.raise_for_status()
weather_data=response.json()

will_rain=False
for hour_data in weather_data["list"]:
    condition_code=hour_data["weather"][0]["id"]
    # print(condition_code)
    if int(condition_code) <= 500:
        will_rain=True
if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="It's going to rain today! Remember to bring umbrella🌧️☔",
        from_="+12316557971",
        to=your_verified_number,
    )
    print(message.status)

