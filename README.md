### Disclaimer:
Unoptimized, ugly, lazy code. Just enough for research purpose.

Use Python 3 + Excel (O365 build 2025+ for some cell functions)

only consider 一般形. Seven-pairs is not considered
---

### Gen 3n tiles (n blocks)
- 3tiles
- 6tiles
- 9tiles
- 12tiles

### Add Pair from previous result (3n+2 agari form)
- 5tiles
- 8tiles
- 11tiles
- 14tiles

### Remove 1 tile to get the tenpai form
- 4tiles
- 7tiles
- 10tiles
- 13tiles

### Find the machi of these tenpai shapes
- 4tiles_machi
- 7tiles_machi
- 10tiles_machi
- 13tiles_machi


### Add one tile that is not agari for tenpai form (drawn tile)
(Note: It must be in headless form, aka MW. MP is covered in 5tiles //see Notation)
- 5tiles_tenpai
- 8tiles_tenpai
- 11tiles_tenpai
- 14tiles_tenpai

---

### Alternative method to verify the 13tiles Algo
(Input: 5tiles, 5tiles_tenpai, 6tiles, 7tiles, 7tiles_machi, 13tiles, 13tiles_machi; 5tiles machi is calculated without output to file)
- 13tiles_Algo.csv (colon-separated) / 13tiles-algo.ipynb

[Google Sheet for easier read](https://docs.google.com/spreadsheets/d/1AXQvBN4qVLOB-tgFwsM7Ke_HQBZd1_JQesVMOYPM3zg/)


---

Notation:

* P: Pair (e.g. 33)
* W: Wait (e.g. 13, 23, 33)
* M: Mentsu (e.g. 234, 333)
* c1, c2, c3, c4: Count 1-4, tiles that used X times in the hand. (e.g. 333455s, 4s=c1, 5s=c2, 3s=c3)
* X-0-X: Hand separated by at least one tile (e.g. 2346789 is 3-0-4; 111236789 is 5-0-4)
* X-00-X: Hand separated by at least two tiles (e.g. 11122255567889 is 7-00-7)


