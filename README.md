# Homework 4: Museum Search Engine

## Context

In this assignment we will build a Binary Search Tree (BST) and use it to search the [Museum of Modern Art](https://moma.org) catalog.


## Part 1: Build a Binary Search Tree

The homework repository comes with a template file containing a skeleton for the `BinarySearchTree` class. Review the code in `bst.py` to ensure you understand how it works and what you need to complete.

**Note:** you should be able to reuse some of your BST code from labs for this assignment.

### Implement `insert(key, value)`

Insert the given `value` into the tree, with `key`.

- Your tree must be a BST, but does not need to be self-balancing.
- If the `key` is already in the tree, overwrite the previous `value`. (You should not encounter this case in this assignment unless you use the wrong keys.)

### Implement `find(key)`

Find the node with the given `key` and return its `value`.

- If the `key` is not found in the tree, return `None`

### Implement `contains(key)`

Return `True` if the given `key` exists in the tree, otherwise return `False`.

### Implement `find_range(low, high)`

Return a list containing every `value` whose key is between `low` (inclusive) and `high` (exclusive), in sorted order by key.

- If the range contains no values, return an empty list.

### Implement `size()`

Return the number of nodes in the tree.


### Implement `remove(key)`

Remove the node for the given `key`.

- There are three cases to handle. The two easy cases are a node with no children (just remove the parent's reference to the node) and a node with one child (replace the parent's reference with a reference to its only child). If the node being removed has two children, replace it with its in-order successor, which is the smallest node in its right subtree.
- If the `key` is not found in the tree, do nothing.


## Part 2: Create the museum catalog

In this part of the homework we will build a search engine for the [Museum of Modern Art (MoMA)](https://www.moma.org/search/). MoMA publishes their entire art catalog online and is included in the template repository as CSV files. A database usually has structured data so you know which fields are searchable. We will search for artists by their name, artwork by its name, and artwork by a specific artist. Let's start by creating classes to represent a single `Artist` and single `Artwork`, then read each CSV file into instances of them. 

### Implement `Artist` and `Artwork` classes

Review the CSV files to understand their contents and add appropriate fields to the classes. You may want to add some methods as well depending on how you structure your data.

### Implement `load_catalog()`

**Artwork**
`artworks.csv` contains all artwork in the MoMA catalog along with some data about each piece, one per line. A brief explanation of some of the fields is given below (the actual file has many more fields).

| Field | Description |
| --- | --- |
| Title | Title of the artwork |
| Date | Date of the artwork, in YYYY-MM-DD format|
| AccessionNumber | Unique ID of the artwork |
| DateAcquired | Date the museum acquired the artwork |
| Classification | Type of artwork |
| URL | URL on the MoMA website |
| OnView | Building location if the artwork is currently being exhibited, or empty if not |

**Artists**
`artists.csv` contains all artists who have any work in the MoMA catalog, one artist per line. A brief explanation of some of the fields is given below (the actual file has many more fields).

| Field | Description |
| --- | --- |
| ConstituentID | A unique number associated with the artist |
| DisplayName | The artist name |
| ArtistBio | A brief description of the artist |
| Nationality | Country of residence | 
| Gender | Artist gender, if known |
| BeginDate | Usually year of birth, if known |
| EndDate | Usually year of death, if known |

**Mapping artists to their work**
`artwork_artist_mapping.csv` contains a mapping of all artists to their artwork. Since artwork can (and often does) have multiple artists, we need a way to map a single `Artwork` to all the `Artists` who created it. Not all art has a known artist.

| Field | Description |
| --- | --- |
| Title | The title of the artwork |
| ArtistDisplayName | The artist name |

In our catalog, all artwork titles are unique and all artist names are unique, but artists may have multiple artworks. You can use this table both to look up all artists who created an artwork, and also all the artwork that an artist has created. 


## Part 3: Search the catalog

Now that you have a catalog which can load `Artwork` and `Artist` instances, and can link each artist to their work (and vice versa), we want to search the catalog. We will implement search using the BST you created in Part 1 of this assignment. Since the BST has only a single key, each type of search we want to support will need to be implemented using a separate BST with an appropriate key/value mapping, known as a "search index". 

### Implement `find_artwork_by_title()`

Given an exact title (as it appears in our catalog), find the `Artwork` with that title. If no such artwork is found, return `None`.

- Populate this search index in `load_catalog()`
- Your search index should be an artwork name `str` to `Artwork` mapping.
- Artwork titles are guaranteed to be unique and would make a great key.

### Implement `find_artist_by_name()`

Given an exact artist name (as it appears in our catalog), find the `Artist` with that name. If no such artist is found, return `None`.

- Populate this search index in `load_catalog()`
- Your search index should be an artist name `str` to `Artist` mapping.
- Artist names are guaranteed to be unique and would make a great key.

### Implement `list_artwork()`

Given an exact artist name (as it appears in our catalog), find all `Artwork` created by that artist. If no such artwork is found, return an empty list.

- Populate this search index in `load_catalog()`.
- This will use data from the `artwork_artist_mapping.csv` file.
- You will need a way to map multiple `Artwork` to a single `Artist`. There are a few ways you can choose to implement this, but it must not result in a linear scan of all `Artist` or `Artworks`.
- Optional: if you store your mapping in BST, you can return results in sorted order by title or date. Remember that titles are unique but dates may not be.


### Implement `list_artists()`

Given an exact artwork title (as it appears in our catalog), find all `Artists` who created it. If no such artists were found, return an empty list.

- Populate this search index in `load_catalog()`.
- This will use data from the `artwork_artist_mapping.csv` file.
- You will need a way to map multiple `Artists` to a single `Artwork`. There are a few ways you can choose to implement this, but it must not result in a linear scan of all `Artist` or `Artworks`.
- Optional: if you store your mapping in BST, you can return results in sorted order by name or by birth date. Remember that names are unique but birth dates may not be.

## Part 4: Autocomplete

Our catalog has a lot of artwork with similar titles (e.g., there are thousands of "Untitled" works, each with a unique sequence number, like "Untitled (#100)"), and artists with the same first names. We will add autocomplete to our catalog to make it easier to search.

### Implement `autocomplete_artist_name()`

Given a prefix, find all artists whose name starts with that prefix. This will require the use of your BST's `find_range()` method. You need to think about how to specify your `low` and `high` values to include all artists whose names start with that prefix. If no such artists were found, return an empty list.

- You may need a new search index for this, or may be able to reuse the one you built in `find_artist_by_name()`
- Return the list of artist names in alphabetical order (as they appear in the catalog).
- **Hint:** how would you return all artists that start with "A" but not "B"? 

### Implement `autocomplete_artwork_title()`

Given a prefix, find all artwork whose title starts with that prefix. If no such artwork is found, return an empty list.

- You may need a new search index for this, or may be able to reuse the one you built in `find_artwork_by_title()`
- Return the list of artwork titles in alphabetical order (as they appear in the catalog).

### Example output

```
$ python museum.py 
Finding artist "Leonora Carrington"...
Leonora Carrington (British, 1917–2011, British, female)

Finding artwork "Olympic Sculpture Park, Seattle (#1)"...
Olympic Sculpture Park, Seattle (#1) - https://www.moma.org/collection/works/164001 (Colored pencil and ink on paper, 2001)

Finding artists of "Olympic Sculpture Park, Seattle"...
Marion Weiss (American, born 1957, American, female)
Michael Manfredi (American, American, male)

Finding artwork by "Leonora Carrington"...
Kitchen Clock (Pendule de la cuisine) - https://www.moma.org/collection/works/221926 (Watercolor, gouache, and pencil on colored paper, 1943)
And Then We Saw the Daughter of the Minotaur - https://www.moma.org/collection/works/393384 (Oil on canvas, 1953)
Untitled from VVV Portfolio (#1) -  (Etching, 1942)
Woman on a Bicycle - https://www.moma.org/collection/works/187412 (Ballpoint pen on paper, 1950)
Green Tea - https://www.moma.org/collection/works/297568 (Oil on canvas, 1942)
VVV Portfolio - https://www.moma.org/collection/works/32002 (Portfolio of five etchings (one with aquatint), three duplicated drawings (two watercolor on paper and one crayon on paper), one collage, one engraving, and one gelatin silver print, 1942)

Autocompleting artists named "Louise"...
Louise Bourgeois
Louise Breslau
Louise Campbell
Louise Dahl-Wolfe
Louise Despont
Louise Hopkins
Louise Kruger
Louise Lawler
Louise Lemoine
Louise Nevelson
Louise Wilson

Autocompleting artwork titled "Sleeping Figure"...
Sleeping Figure
Sleeping Figure (#1)
Sleeping Figure (Figure endormie)
Sleeping Figure, only state
```


## Analysis

- How was searching the BST different from searching a hash table? How was it similar?
- Explain how you chose to map artists and artwork. What complications did you encounter? 
- Since our catalog never changed during the searches, how could we have used sorted arrays to build our search indexes?
- Provide an analysis of the runtime and storage complexity of your solution. You will need at least two terms: the number of artists, and number of artwork, and depending on your implementation may need more. 
- How long did you spend on this assignment?

Write your answers in a file named `answers.txt`. Add it to your repository and commit it with the rest of your code.


## Acknowledgements

MoMA catalog data is from their [open dataset on Github](https://github.com/MuseumofModernArt/collection).
