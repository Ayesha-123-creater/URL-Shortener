import pyshorteners
url=input("Enter the URL to shorten:")
shortener=pyshorteners.Shortener()
shortened_url=shortener.tinyurl.short(url)
print("Shortener URL:",shortened_url)