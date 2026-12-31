# Comic, edit, posting

## Approval comic

One frame a key moment: hook, setup, clue, turn, scare, twist, ending. 8 frames for a short film, up to 16 for a long one. Render small (`sh run.sh film.py <shot> 432 4 <second> t`, or 648 for a nicer page), choose the most telling moment of each shot, then:

`comic.json`: `{"title":"...","sub":"Part 1","panels":[{"img":"t/chase/0024.png","text":"what we hear or what happens","note":"hook"}]}`
`python3 comic.py comic.json out/comic` -> pages of 4.

Look at each page yourself first. Send it with one question: OK, or what should change? Changes here cost minutes; after the render they cost hours. If a new character appears, send a character sheet (front, side, face) before the comic.

## Titles

Edit the words in `titles.py`, run it, look at the PNGs over a real frame. Hindi is drawn by the browser because simple text tools break the joined letters. Times are at the top of `assemble.py`. Hide the badge in shots with their own screen text and in black frames.

End card: the question, "Part N+1", one call to action. 3-4.5 s, with the last picture blurred behind it and the sound still alive under it.

## Final file

`assemble.py` writes H.264, CRF 18 with a 5.2 Mbit/s cap, AAC 192k, moov atom first, two-pass loudness. Instagram compresses again: a clean 1080 source with moderate bitrate survives better than a huge file. Fine grain and heavy rain cost quality after upload, so keep them light.

## Thumbnail / cover

Separate picture, not a random frame: one face with an emotion and one wrong thing, strong light against dark, 2-3 big words. Test it at 200 px wide: is it clear? Keep the words inside the middle 1080x1350 because the profile grid cuts the rest.

## Posting

Only after a clear yes for this film, platform and time. Use whatever connector the person has linked for Instagram, YouTube or Facebook; if there is none, give them the file, the title and the caption to post themselves.

- **Caption:** one hook line in the audience's language, one question that is easy to answer in a comment, at most 5 hashtags.
- Many posting tools need a public link to the mp4, with the right file type. Check that it answers 200 before the posting time.
- **Before every upload, list the latest uploads and check that this film is not there yet.** After an error, check again before retrying: some errors come after the upload has worked.
- Say that voices or pictures are AI-made where the platform asks for it.
- Replies: warm, short, as the page. Never claim to be a person, never leak the next part.
- After 24 h note views, average watch time, skip rate, shares. If people leave in the first 3 s, change the opening, not the length.
