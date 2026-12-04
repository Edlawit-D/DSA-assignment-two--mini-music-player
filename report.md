# music_player_list.py and music_player_test.py reports

1. Design diagrams

1.1. design diagrams for the singly linkedlist

[song A | next] ---> [song B| next] ---> [song C| None]

with the head pointing to song A, the tail Song C, with Song B selected 

1.2.design diagrams for doubly linkedlist

None <--- [Song A] <===> [song B] <===> [song c] --->None

Doubly linkedlist with previous pointer in addition to the other pointers in other linkedlists

with head=song A, tail=song C , head.previous=None, tail.next=None, and song B selected

1.3 design diagrams for circular linkedlist

[song A|next] ---> [song B|next] ---> [song C|next]
 ▲                                            │
 └────────────────────────────────────────────┘

with head=song A, tail=song C, tail.next=head, no previous attribute and song B selected



2.complexity analysis, 
with singly refering singly linkedlist, doubly refering doubly linkedlist, and circular refrring circular linkedlist n=the number of songs in the playlist and k the number of matching songs returned by search_song()

| Operation | Singly Linked (Time / Space) | Doubly Linked (Time / Space) | Circular Singly (Time / Space) |
| :--- | :--- | :--- | :--- |
| **`add_song(song)`** | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ |
| **`insert_song(pos, song)`** | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ |
| **`remove_song(song_ID)`** | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ |
| **`search_song(title)`** | $O(n)$ / $O(k)$ | $O(n)$ / $O(k)$ | $O(n)$ / $O(k)$ |
| **`current_song()`** | $O(1)$ / $O(1)$ | $O(1)$ / $O(1)$ | $O(1)$ / $O(1)$ |
| **`next_song()`** | $O(1)$ / $O(1)$ | $O(1)$ / $O(1)$ | $O(1)$ / $O(1)$ |
| **`previous_song()`** | *N/A* | $O(1)$ / $O(1)$ | *N/A* |
| **`display_playlist()`** | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ |
| **`total_duration()`** | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ |
| **`reverse_playlist()`** | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ | $O(n)$ / $O(1)$ |

3. Comparative Reasoning & Variant Selection

* Singly & Circular Singly Nodes:** Each node stores two object references (`song` and `next`). On a 64-bit Python runtime (8 bytes per pointer), this incurs **16 bytes** of reference overhead per node on top of standard Python object headers.
* Doubly Nodes:** Each node stores three object references (`song`, `next`, and `prev`), incurring **24 bytes** of reference overhead per node (50% more pointer memory than singly nodes) and requiring extra pointer assignments during insertions, deletions, and reversals.

# Recommended Variant for Backward Navigation
For a playlist requiring backward navigation (`previous_song()`), the **Doubly Linked Playlist** is the optimal choice:
* Constant-Time Rewind ($O(1)$):** Every node maintains a direct `prev` reference, allowing instant backward traversal regardless of playlist length.
* Why Singly/Circular Fall Short:** Simulating `previous_song()` in a singly or circular singly list requires traversing from `head` until reaching the node whose `.next` equals `current`, degrading backward navigation to $O(n)$ linear time per step.

---

4. Testing Summary & Edge-Case Verification

All three variants were verified using automated assertion scripts (`music_player_test.py`) covering:
* Boundary & Empty States:** Confirmed `head`, `tail`, and `current` remain `None` when initialized or emptied, and linear lists halt cleanly at boundaries while circular lists wrap from `tail` to `head`.
* Selection & Deletion Integrity:** Confirmed first insertion selects the track, subsequent insertions and in-place reversals preserve `current`, and deleting `current` shifts selection to its successor (or predecessor at linear tail).
* Input Rejection & Circular Termination:** Verified duplicate IDs, non-positive durations, and out-of-range indices are rejected without mutating pointers, and circular traversals terminate after visiting all $n$ nodes once.

