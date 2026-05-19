'''
Jake
IS 303 - A03

Playlist Analyzer
keeps track of songs in a playlist and tells u stuff about it

Inputs:
- how many songs (int)
- for each one: title, duration in min, genre

Processes:
- shove all the songs into a list of dictionaries
- Transform: lowercase the genres so capital letters dont break stuff
- Accumulator: add up all the minutes
- Min/Max: figure out which song is longest
- Search: see if a song the user types in is actually in there
- Filter: grab the songs that match a genre

Outputs:
- prints out all the songs
- prints the total time, longest one, the search result, and the genre list
'''

numSongs = int(input("How many songs are in your playlist? "))

songs = []

for i in range(numSongs):
    songNum = i + 1
    title = input(f"Song {songNum} title: ")
    duration = float(input(f"Song {songNum} duration (minutes): "))
    genre = input(f"Song {songNum} genre: ")
    newSong = {"title": title, "duration": duration, "genre": genre}
    songs.append(newSong)


# making everything lowercase bc rock and Rock should be the same thing
for s in songs:
    s["genre"] = s["genre"].lower().strip()


pickedGenre = input("What genre do you want to filter by? ").lower().strip()
searchTitle = input("Type a song title to search for: ")


# add up all the minutes
totalTime = 0
for s in songs:
    totalTime = totalTime + s["duration"]


# count em up. could prob use len() but whatever
songCount = 0
for s in songs:
    songCount = songCount + 1


# longest song. just say the first one is the longest then check the rest
longest = songs[0]
for s in songs:
    if s["duration"] > longest["duration"]:
        longest = s


# go thru and see if the song they typed is in there
foundSong = None
for s in songs:
    if s["title"] == searchTitle:
        foundSong = s


# get only the songs that are the right genre
matchingSongs = []
for s in songs:
    if s["genre"] == pickedGenre:
        matchingSongs.append(s["title"])


print("-----")
print("Your Playlist")
print("-----")

for s in songs:
    print(f"{s['title']} - {s['duration']} min ({s['genre']})")

print("")
print("-----")
print(f"Total songs: {songCount}")
print(f"Total playtime: {totalTime} minutes")
print(f"Longest song: {longest['title']} ({longest['duration']} min)")


if foundSong != None:
    print(f"Found '{searchTitle}' - {foundSong['duration']} min ({foundSong['genre']})")
else:
    print(f"Could not find '{searchTitle}' in the playlist")


if len(matchingSongs) > 0:
    # smush all the titles into one string w commas
    genreList = ""
    for t in matchingSongs:
        genreList = genreList + t + ", "
    # chop off the last comma
    genreList = genreList[0:len(genreList)-2]
    print(f"Songs in {pickedGenre}: {genreList}")
else:
    print(f"No songs in {pickedGenre}")
