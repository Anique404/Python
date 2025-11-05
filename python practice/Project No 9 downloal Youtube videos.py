 # for 1 video download
"""
from pytube import YouTube
you_tube1=YouTube("https://www.youtube.com/watch?v=OhoOxic7rt0")

print(you_tube1.title)
print(you_tube1.thumbnail_url)

# videos=you_tube1.streams.all()   # download video
videos = you_tube1.streams.filter(only_audio=True) # download audio
vid=list(enumerate(videos))

for i in vid:
    print(i)

print()
strm=int(input("enter : "))

videos[strm].download()

print("successfully")
"""
# playlist download

from pytube import Playlist

py=Playlist("https://www.youtube.com/playlist?list=PLjVLYmrlmjGdC5i7S15KGwITE3IqYfmYR")

print(py.title)

for video in py.videos:
      video.streams.first().download()

print("successfully")