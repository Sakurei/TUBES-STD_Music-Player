from dataclasses import dataclass
from typing import Optional, List
import os

APP_DIR = os.path.dirname(os.path.abspath(__file__))

def fullpath(rel: str) -> str:
    return os.path.join(APP_DIR, rel)

def _norm(s: str) -> str:
    return s.strip().lower()

def _eq(a: str, b: str) -> bool:
    return _norm(a) == _norm(b)

@dataclass
class TrackNode:
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    path: str

    next_all: Optional["TrackNode"] = None
    next_artist: Optional["TrackNode"] = None
    next_genre: Optional["TrackNode"] = None
    next_mood: Optional["TrackNode"] = None

@dataclass
class KeyNode:
    name: str
    head: Optional[TrackNode] = None
    next: Optional["KeyNode"] = None

class MusicMLL:
    def __init__(self):
        self.all_head: Optional[TrackNode] = None
        self.all_tail: Optional[TrackNode] = None
        self.artist_head: Optional[KeyNode] = None
        self.genre_head: Optional[KeyNode] = None
        self.mood_head: Optional[KeyNode] = None
        self.next_id: int = 1

    def _find_key(self, head: Optional[KeyNode], name: str) -> Optional[KeyNode]:
        cur = head
        while cur:
            if _eq(cur.name, name):
                return cur
            cur = cur.next
        return None

    def _get_or_create_key(self, which: str, name: str) -> KeyNode:
        if which == "artist":
            head = self.artist_head
        elif which == "genre":
            head = self.genre_head
        else:
            head = self.mood_head

        k = self._find_key(head, name)
        if k:
            return k

        k = KeyNode(name=name, head=None, next=head)
        if which == "artist":
            self.artist_head = k
        elif which == "genre":
            self.genre_head = k
        else:
            self.mood_head = k
        return k

    def add_track(self, title: str, artist: str, genre: str, mood: str, path: str) -> TrackNode:
        a = self._get_or_create_key("artist", artist)
        g = self._get_or_create_key("genre", genre)
        m = self._get_or_create_key("mood", mood)

        t = TrackNode(
            id=self.next_id,
            title=title,
            artist=artist,
            genre=genre,
            mood=mood,
            path=path,
        )
        self.next_id += 1

        # list utama: tail insert
        if self.all_head is None:
            self.all_head = self.all_tail = t
        else:
            self.all_tail.next_all = t
            self.all_tail = t

        # index artist/genre/mood: head insert
        t.next_artist = a.head
        a.head = t

        t.next_genre = g.head
        g.head = t

        t.next_mood = m.head
        m.head = t

        return t

    def find_by_id(self, track_id: int) -> Optional[TrackNode]:
        cur = self.all_head
        while cur:
            if cur.id == track_id:
                return cur
            cur = cur.next_all
        return None

    def list_all(self) -> List[TrackNode]:
        out = []
        cur = self.all_head
        while cur:
            out.append(cur)
            cur = cur.next_all
        return out

    def _collect_sorted(self, head: Optional[TrackNode], next_attr: str) -> List[TrackNode]:
        v = []
        cur = head
        while cur:
            v.append(cur)
            cur = getattr(cur, next_attr)
        v.sort(key=lambda x: x.id)
        return v

    def list_by_artist(self, artist: str) -> List[TrackNode]:
        k = self._find_key(self.artist_head, artist)
        return self._collect_sorted(k.head, "next_artist") if k else []

    def list_by_genre(self, genre: str) -> List[TrackNode]:
        k = self._find_key(self.genre_head, genre)
        return self._collect_sorted(k.head, "next_genre") if k else []

    def list_by_mood(self, mood: str) -> List[TrackNode]:
        k = self._find_key(self.mood_head, mood)
        return self._collect_sorted(k.head, "next_mood") if k else []
