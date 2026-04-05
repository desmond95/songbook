

# Creating a class object for songbook called Discography. 
# Discography will contain a dictionary of albums and a list of songs for a paticular artist.

class Discography:
     def __init__(self, artist, total_albums, total_songs, status):
        self.artist = artist
        self.total_albums = total_albums
        self.total_songs = total_songs
        self.status = status
        self._albums = {} # Private dictionary to store albums
