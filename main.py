

# Creating a class object for songbook called Discography. 
# Discography will contain a dictionary of albums and a list of songs for a paticular artist.

class Discography:
    def __init__(self, artist, status):
        self.artist = artist
        self._total_albums = 0
        self._total_songs = 0
        self.status = status
        self._albums = {} # Private dictionary to store albums
    
    def add_album(self, album_name, songs): # Adds an album to the discography.
        # album_name is the name of the album to be added.
        # songs is a list of songs in the album.
        if album_name in self._albums:
            print(f"Album {album_name} already exists in the discography.")
            return
        self._albums[album_name] = songs
        self.total_albums += 1
        self.total_songs += len(songs)
        print(f"Album {album_name} added to the discography.")

    def get_album(self, album_name): # Gets an album from the discography.
        # album_name is the name of the album to be retrieved.
        if album_name not in self._albums:
            print (f"Album {album_name} not found in the discography.")
            return
        return self._albums[album_name]

Mariah_Carey = Discography("Mariah Carey", "In Progress")

print (Mariah_Carey.artist, Mariah_Carey.status)

