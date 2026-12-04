from music_player_lists import Song, singly_linked_playlist, Doubly_linked_playlist, circular_linked_playlist


def make_sample_songs():
    """Creates sample songs for Section 7 demo and automated tests."""
    a = Song(1, "Tizita", "Mahmoud Ahmed", "Ere Mela Mela", 180)
    b = Song(2, "Yene Felagote", "Aster Aweke", "Aster", 240)
    c = Song(3, "Eyoha Abebaye", "Teddy Afro", "Ethiopia", 200)
    d = Song(4, "tizita", "Mulatu Astatke", "Ethio Jazz", 150)  # Duplicate title, different case & ID
    return a, b, c, d


def verify_singly_pointers(pl):
    """Verifies head, tail, current, and next pointers in singly_linked_playlist."""
    if pl.size == 0:
        assert pl.head is None and pl.tail is None and pl.current is None
        return
    assert pl.tail.next is None
    curr = pl.head
    count = 0
    while curr is not None:
        count += 1
        if curr.next is None:
            assert curr is pl.tail
        curr = curr.next
    assert count == pl.size


def verify_doubly_pointers(pl):
    """Verifies forward and backward links in Doubly_linked_playlist."""
    if pl.size == 0:
        assert pl.head is None and pl.tail is None and pl.current is None
        return
    assert pl.head.prev is None
    assert pl.tail.next is None
    curr = pl.head
    count = 0
    while curr is not None:
        count += 1
        if curr.next is not None:
            assert curr.next.prev is curr
        else:
            assert curr is pl.tail
        curr = curr.next
    assert count == pl.size


def verify_circular_pointers(pl):
    """Verifies tail.next == head and single-pass termination in circular_linked_playlist."""
    if pl.size == 0:
        assert pl.head is None and pl.tail is None and pl.current is None
        return
    assert pl.tail.next is pl.head
    curr = pl.head
    count = 0
    while True:
        count += 1
        if count == pl.size:
            assert curr is pl.tail
            assert curr.next is pl.head
            break
        curr = curr.next
    assert count == pl.size


def test_common_operations(PlaylistClass, verify_fn):
    """Tests all shared methods and Section 6 edge cases."""
    pl = PlaylistClass()
    verify_fn(pl)

    # 1. Empty list operations
    assert pl.current_song() is None
    assert pl.total_duration() == 0
    assert pl.search_song("Tizita") == []
    assert pl.next_song() is None
    pl.remove_song(999)

    a, b, c, d = make_sample_songs()

    # 2. Invalid inputs rejected without modifying playlist
    bad_duration = Song(10, "Bad", "Artist", "Album", 0)
    neg_duration = Song(11, "Neg", "Artist", "Album", -25)
    pl.add_song(bad_duration)
    pl.add_song(neg_duration)
    assert pl.insert_song(-1, a) is False
    assert pl.insert_song(1, a) is False
    assert pl.size == 0
    verify_fn(pl)

    # 3. First insertion selects song; subsequent insertions preserve selection
    pl.add_song(b)
    assert pl.current_song() is b
    verify_fn(pl)

    # Reject duplicate ID
    dup_id = Song(2, "Duplicate ID", "Artist", "Album", 120)
    pl.add_song(dup_id)
    assert pl.size == 1

    # Insert at head (0) and tail (size) while preserving selected song (b)
    pl.insert_song(0, a)   # Order: A, B
    pl.insert_song(2, c)   # Order: A, B, C
    assert pl.current_song() is b
    assert pl.total_duration() == 620
    verify_fn(pl)

    # 4. Case-insensitive search
    pl.insert_song(1, d)   # Order: A, D, B, C
    matches = pl.search_song("TIZITA")
    assert len(matches) == 2 and a in matches and d in matches
    pl.remove_song(4)      # Back to A, B, C
    verify_fn(pl)

    # 5. Section 7 deletion & reversal trace (B selected -> delete B -> C selected)
    assert pl.current_song() is b
    pl.remove_song(2)      # Order: A, C
    assert pl.current_song() is c
    assert pl.total_duration() == 380
    verify_fn(pl)

    pl.reverse_playlist()  # Order: C, A (C stays selected)
    assert pl.head.song is c
    assert pl.tail.song is a
    assert pl.current_song() is c
    verify_fn(pl)

    # 6. Deleting tail when selected & deleting last remaining song
    pl.next_song()         # Moves to A (the tail)
    assert pl.current_song() is a
    pl.remove_song(1)      # Deletes A; C becomes selected
    assert pl.current_song() is c
    verify_fn(pl)

    pl.remove_song(3)      # Deletes only remaining song C
    assert pl.size == 0
    verify_fn(pl)


def test_navigation_differences():
    """Tests linear boundaries vs circular wrap-around and backward navigation."""
    a, b, c, _ = make_sample_songs()

    # Singly: stops at tail C
    s_pl = singly_linked_playlist()
    for s in (a, b, c):
        s_pl.add_song(s)
    assert s_pl.next_song() is b
    assert s_pl.next_song() is c
    assert s_pl.next_song() is c

    # Doubly: stops at head A and tail C, supports previous_song()
    d_pl = Doubly_linked_playlist()
    for s in (a, b, c):
        d_pl.add_song(s)
    assert d_pl.previous_song() is a
    assert d_pl.next_song() is b
    assert d_pl.next_song() is c
    assert d_pl.next_song() is c
    assert d_pl.previous_song() is b

    # Circular: wraps from tail C back to head A
    c_pl = circular_linked_playlist()
    for s in (a, b, c):
        c_pl.add_song(s)
    assert c_pl.next_song() is b
    assert c_pl.next_song() is c
    assert c_pl.next_song() is a


def run_section_7_demo():
    #Runs and prints the Section 7 demonstration at the pdf
    print("\n=== SECTION 7 DEMONSTRATION ===")
    a, b, c, _ = make_sample_songs()
    pl = Doubly_linked_playlist()
    pl.add_song(a)
    pl.add_song(b)
    pl.add_song(c)

    print("Initial Playlist (Total Duration:", pl.total_duration(), "seconds):")
    print(pl.display_playlist())

    pl.next_song()  # Select B
    print("Currently selected:", pl.current_song())

    pl.remove_song(2)  # Delete B -> C selected, total duration 380s
    print("\nAfter deleting B (Total Duration:", pl.total_duration(), "seconds):")
    print("Currently selected:", pl.current_song())
    print(pl.display_playlist())

    pl.reverse_playlist()  # Order becomes C, A; C stays selected
    print("After reversing remaining playlist:")
    print("Currently selected:", pl.current_song())
    print(pl.display_playlist())


if __name__ == "__main__":
    test_common_operations(singly_linked_playlist, verify_singly_pointers)
    test_common_operations(Doubly_linked_playlist, verify_doubly_pointers)
    test_common_operations(circular_linked_playlist, verify_circular_pointers)
    test_navigation_differences()
    print("\nALL AUTOMATED ASSERTION TESTS PASSED SUCCESSFULLY!")
    run_section_7_demo()
