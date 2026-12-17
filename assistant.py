
import requests
import wikipedia


class Assistant:

    def get_weather(self, city):

        try:
            url = "https://wttr.in/" + city + "?format=j1"

            response = requests.get(url, timeout=10)
            response.raise_for_status()

            data = response.json()

            current = data["current_condition"][0]

            temperature = current["temp_C"]
            description = current["weatherDesc"][0]["value"]
            humidity = current["humidity"]

            return (
                f"The weather in {city} is {description}. "
                f"Temperature is {temperature} degrees Celsius. "
                f"Humidity is {humidity} percent."
            )

        except Exception:
            return "Sorry, I could not fetch weather information."

    def wikipedia_search(self, topic):

        try:
            result = wikipedia.summary(
                topic,
                sentences=3,
                auto_suggest=True
            )

            return result

        except Exception:
            return "Sorry, I could not find that Wikipedia information."

    def get_news(self):

        try:
            url = "https://feeds.bbci.co.uk/news/technology/rss.xml"

            response = requests.get(url, timeout=10)
            response.raise_for_status()

            import xml.etree.ElementTree as ET

            root = ET.fromstring(response.content)

            headlines = []

            for item in root.findall(".//item")[:5]:
                title = item.findtext("title")

                if title:
                    headlines.append(title)

            if headlines:
                return "Here are the latest technology headlines. " + ". ".join(headlines)

            return "No news headlines were found."

        except Exception:
            return "Sorry, I could not fetch the news."
