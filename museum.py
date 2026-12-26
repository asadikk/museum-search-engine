import csv
from typing import NamedTuple
from bst import BinarySearchTree


class Artwork(NamedTuple):
    title: str
    date: str
    accession_number: str
    date_acquired: str
    classification: str
    medium: str
    url: str
    on_view: str
    object_id: int

    def __str__(self) -> str:
        return f"{self.title} - {self.url} ({self.medium}, {self.date})"

class Artist(NamedTuple):
    constituent_id: int
    display_name: str
    artist_bio: str
    nationality: str
    gender: str
    begin_date: int
    end_date: int

    def __str__(self) -> str:
        return f"{self.display_name} ({self.artist_bio}, {self.nationality}, {self.gender})"


class MuseumCatalog:
 
    def load_catalog(self, artwork_csv: str, artist_csv: str, mapping_csv: str) -> None:
        catalog = MuseumCatalog()
        catalog._catalog_helper(artist_csv, artwork_csv)

        with open(mapping_csv, newline="") as file:
            for row in csv.DictReader(file):
                artwork = catalog.artworks_by_title.find(row["Title"])
                artist = catalog.artists_by_name.find(row["ArtistDisplayName"])

                if artwork is None or artist is None:
                    continue

                catalog.artists_by_artwork[artwork.title].add(artist)
                catalog.artworks_by_artist[artist.display_name].add(artwork)

        self.artworks_by_title = catalog.artworks_by_title
        self.artists_by_name = catalog.artists_by_name
        self.artists_by_artwork = catalog.artists_by_artwork
        self.artworks_by_artist = catalog.artworks_by_artist



    def _catalog_helper(self, artist_csv: str, artwork_csv: str) -> None:
        self.artists_by_artwork: dict[str, set[Artist]] = {}
        self.artworks_by_artist: dict[str, set[Artwork]] = {}
        self.artworks_by_title = BinarySearchTree[str, Artwork]()
        self.artists_by_name = BinarySearchTree[str, Artist]()

        with open(artist_csv, newline="") as file:
            for row in csv.DictReader(file):
                artist = Artist(
                    constituent_id=int(row["ConstituentID"] or 0),
                    display_name=row["DisplayName"],
                    artist_bio=row["ArtistBio"],
                    nationality=row["Nationality"],
                    gender=row["Gender"],
                    begin_date=int(row["BeginDate"] or 0),
                    end_date=int(row["EndDate"] or 0),
                )
                self.artists_by_name.insert(artist.display_name, artist)
                self.artworks_by_artist[artist.display_name] = set()

        with open(artwork_csv, newline="") as file:
            for row in csv.DictReader(file):
                artwork = Artwork(
                    title=row["Title"],
                    date=row["Date"],
                    accession_number=row["AccessionNumber"],
                    date_acquired=row["DateAcquired"],
                    classification=row["Classification"],
                    medium=row["Medium"],
                    url=row["URL"],
                    on_view=row["OnView"],
                    object_id=int(row["ObjectID"] or 0),
                )
                self.artworks_by_title.insert(artwork.title, artwork)
                self.artists_by_artwork[artwork.title] = set()


    def find_artwork_by_title(self, artwork_title: str) -> Artwork | None:
        return self.artworks_by_title.find(artwork_title)
    

    def find_artist_by_name(self, artist_name: str) -> Artist | None:
        return self.artists_by_name.find(artist_name)


    def list_artwork(self, artist_name: str) -> list[Artwork]:
        return list(self.artworks_by_artist.get(artist_name, ()))
    
    
    def list_artists(self, artwork_title: str) -> list[Artist]:
        return list(self.artists_by_artwork.get(artwork_title, ()))

    
    def autocomplete_artist_name(self, prefix: str) -> list[str]:
        last_name = max(self.artworks_by_artist, default="")
        artists = self.artists_by_name.find_range(prefix, last_name + "\0")

        names: list[str] = []
        for artist in artists:
            if not artist.display_name.startswith(prefix):
                break
            names.append(artist.display_name)

        return names
    
    
    def autocomplete_artwork_title(self, prefix: str) -> list[str]:
        last_title = max(self.artists_by_artwork, default="")
        artworks = self.artworks_by_title.find_range(prefix, last_title + "\0")

        titles: list[str] = []
        for artwork in artworks:
            if not artwork.title.startswith(prefix):
                break
            titles.append(artwork.title)

        return titles
    

def main() -> None:
    catalog = MuseumCatalog()
    catalog.load_catalog("artworks.csv", "artists.csv", "artwork_artist_mapping.csv")
    
    artist_name = "Leonora Carrington"
    print(f"Finding artist \"{artist_name}\"...")
    artist = catalog.find_artist_by_name(artist_name)
    print(artist)
    
    artwork_title = "Olympic Sculpture Park, Seattle (#1)"
    print(f"Finding artwork \"{artwork_title}\"...")
    artwork = catalog.find_artwork_by_title(artwork_title)
    print(artwork)
    
    print(f"Finding artists of \"{artwork_title}\"...")
    for artist in catalog.list_artists(artwork_title):
        print(artist)
    
    print(f"Finding artwork by \"{artist_name}\"...")
    for artwork in catalog.list_artwork(artist_name):
        print(artwork)
        
    autocomplete_name = "Louise"
    print(f"Autocompleting artists named \"{autocomplete_name}\"...")
    for autocomplete_artist in catalog.autocomplete_artist_name(autocomplete_name):
        print(autocomplete_artist)
    
    autocomplete_title = "Sleeping Figure"
    print(f"Autocompleting artwork titled \"{autocomplete_title}\"...")
    for autocomplete_artwork in catalog.autocomplete_artwork_title(autocomplete_title):
        print(autocomplete_artwork)
        

if __name__ == "__main__":
    main()
