import os
import pygame

from header import MusicMLL, fullpath

mll = MusicMLL()

def audio_init():
    pygame.mixer.init()

def play_path(path: str) -> bool:
    if not os.path.exists(path):
        print("File tidak ditemukan:", path)
        return False
    try:
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()
        return True
    except pygame.error as e:
        print("pygame.error:", e)
        return False

def pause():
    pygame.mixer.music.pause()

def resume():
    pygame.mixer.music.unpause()

def stop():
    pygame.mixer.music.stop()

def seed_demo():
    # GANTI sesuai nama file beneran di folder music/
    mll.add_track("Itte.", "Yorushika", "J-Pop", "sad", fullpath(r"D:\Tugas_Telkom\semester3\Struktur-Data\TubesSTD\music\itte.mp3"))
    mll.add_track("Hitchcock", "Yorushika", "J-Pop", "energetic", fullpath(r"music\hitchcock.mp3"))
    mll.add_track("Seishun Complex", "Kessoku Band", "J-Rock", "energetic", fullpath(r"music\seishun_complex.mp3"))

def menu():
    print("\n=== MENU ===")
    print("1. List playlist")
    print("2. Search by artist")
    print("3. Search by genre")
    print("4. Search by mood")
    print("5. Play by id")
    print("6. Pause")
    print("7. Resume")
    print("8. Stop")
    print("0. Keluar")

def main():
    audio_init()
    seed_demo()

    while True:
        menu()
        c = input("Pilih: ").strip()

        if c == "0":
            stop()
            break

        elif c == "1":
            for t in mll.list_all():
                print(f"- [{t.id}] {t.title} - {t.artist} | {t.genre} | {t.mood} | {t.path}")

        elif c == "2":
            a = input("Artist: ").strip()
            res = mll.list_by_artist(a)
            for t in res:
                print(f"- [{t.id}] {t.title} | {t.genre} | {t.mood}")
            if not res:
                print("(Tidak ada)")

        elif c == "3":
            g = input("Genre: ").strip()
            res = mll.list_by_genre(g)
            for t in res:
                print(f"- [{t.id}] {t.title} - {t.artist} | {t.mood}")
            if not res:
                print("(Tidak ada)")

        elif c == "4":
            md = input("Mood: ").strip()
            res = mll.list_by_mood(md)
            for t in res:
                print(f"- [{t.id}] {t.title} - {t.artist} | {t.genre}")
            if not res:
                print("(Tidak ada)")

        elif c == "5":
            tid = int(input("ID: ").strip())
            t = mll.find_by_id(tid)
            if not t:
                print("ID tidak ditemukan.")
                continue
            if play_path(t.path):
                print(f"Now playing: [{t.id}] {t.title} - {t.artist}")

        elif c == "6":
            pause()

        elif c == "7":
            resume()

        elif c == "8":
            stop()

        else:
            print("Pilihan tidak ada.")

if __name__ == "__main__":
    main()
