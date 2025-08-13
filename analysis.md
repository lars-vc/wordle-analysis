# Wordle analysis
Analysis is done on wordle answerset
## Total letter distribution
The distribution of all letters:

![image](./images/total_letter_dist.png)

Early hypothesis makes **roate** a good starter word. However this does not consider positioning of letters

## Distribution for each position
### 1
![image](./images/1th_letter_dist.png)
### 2
![image](./images/2th_letter_dist.png)
### 3
![image](./images/3th_letter_dist.png)
### 4
![image](./images/4th_letter_dist.png)
### 5
![image](./images/5th_letter_dist.png)

## Best scoring words purely on occurrence
If we only consider occurrence of letters as important (getting yellow matches) then we get following top 50 list (words chosen from all legal words wordle accepts, ergo can be non answer words):

1. "oater" score: 4584
2. "orate" score: 4584
3. "roate" score: 4584
4. "realo" score: 4571
5. "alert" score: 4547
6. "alter" score: 4547
7. "artel" score: 4547
8. "later" score: 4547
9. "ratel" score: 4547
10. "taler" score: 4547
11. "aeros" score: 4523
12. "arose" score: 4523
13. "soare" score: 4523
14. "irate" score: 4501
15. "retia" score: 4501
16. "terai" score: 4501
17. "tiare" score: 4501
18. "arets" score: 4499
19. "aster" score: 4499
20. "earst" score: 4499
21. "rates" score: 4499
22. "reast" score: 4499
23. "resat" score: 4499
24. "sater" score: 4499
25. "stare" score: 4499
26. "stear" score: 4499
27. "strae" score: 4499
28. "tares" score: 4499
29. "tarse" score: 4499
30. "taser" score: 4499
31. "tears" score: 4499
32. "teras" score: 4499
33. "ariel" score: 4488
34. "raile" score: 4488
35. "arles" score: 4486
36. "earls" score: 4486
37. "laers" score: 4486
38. "lares" score: 4486
39. "laser" score: 4486
40. "lears" score: 4486
41. "rales" score: 4486
42. "reals" score: 4486
43. "seral" score: 4486
44. "aesir" score: 4440
45. "arise" score: 4440
46. "raise" score: 4440
47. "reais" score: 4440
48. "serai" score: 4440
49. "seria" score: 4440
50. "antre" score: 4404

Words got a score by summing the occurrence of their letters. Note, words with duplicate letters were removed, because then the best word would be 'areae'. 
## Keeping in mind position
Best words on letter occurrence within position sorted on posscore
1. "saine" basescore: 4116 posscore: 1539 sum: 5655 is_answer: False
2. "soare" basescore: 4523 posscore: 1522 sum: 6045 is_answer: False
3. "saice" basescore: 4018 posscore: 1507 sum: 5525 is_answer: False
4. "slane" basescore: 4162 posscore: 1475 sum: 5637 is_answer: False
5. "soily" basescore: 3231 posscore: 1436 sum: 4667 is_answer: False
6. "slate" basescore: 4318 posscore: 1432 sum: 5750 is_answer: True
7. "soave" basescore: 3778 posscore: 1417 sum: 5195 is_answer: False
8. "samey" basescore: 3613 posscore: 1412 sum: 5025 is_answer: False
9. "sauce" basescore: 3814 posscore: 1406 sum: 5220 is_answer: True
10. "slice" basescore: 3759 posscore: 1403 sum: 5162 is_answer: True
11. "savey" basescore: 3449 posscore: 1400 sum: 4849 is_answer: False
12. "shale" basescore: 3976 posscore: 1399 sum: 5375 is_answer: True
13. "saute" basescore: 4068 posscore: 1395 sum: 5463 is_answer: True
14. "share" basescore: 4157 posscore: 1387 sum: 5544 is_answer: True
15. "souce" basescore: 3592 posscore: 1381 sum: 4973 is_answer: False
16. "shine" basescore: 3528 posscore: 1379 sum: 4907 is_answer: True
17. "suite" basescore: 3763 posscore: 1377 sum: 5140 is_answer: True
18. "crane" basescore: 4150 posscore: 1375 sum: 5525 is_answer: True
19. "seity" basescore: 3721 posscore: 1375 sum: 5096 is_answer: False
20. "slaty" basescore: 3512 posscore: 1374 sum: 4886 is_answer: False
21. "saint" basescore: 3615 posscore: 1370 sum: 4985 is_answer: True
22. "soapy" basescore: 3185 posscore: 1364 sum: 4549 is_answer: True
23. "slade" basescore: 3982 posscore: 1362 sum: 5344 is_answer: False
24. "slier" basescore: 4181 posscore: 1361 sum: 5542 is_answer: False
25. "shone" basescore: 3611 posscore: 1356 sum: 4967 is_answer: True
26. "sonce" basescore: 3699 posscore: 1353 sum: 5052 is_answer: False
27. "salet" basescore: 4318 posscore: 1352 sum: 5670 is_answer: False
28. "stane" basescore: 4175 posscore: 1352 sum: 5527 is_answer: False
29. "brane" basescore: 3955 posscore: 1350 sum: 5305 is_answer: False
30. "saucy" basescore: 3008 posscore: 1348 sum: 4356 is_answer: True

Best words on letter occurrence within position sorted on sum
1. "soare" basescore: 4523 posscore: 1522 sum: 6045 is_answer: False
2. "roate" basescore: 4584 posscore: 1251 sum: 5835 is_answer: False
3. "stare" basescore: 4499 posscore: 1320 sum: 5819 is_answer: True
4. "sater" basescore: 4499 posscore: 1310 sum: 5809 is_answer: False
5. "arose" basescore: 4523 posscore: 1243 sum: 5766 is_answer: True
6. "orate" basescore: 4584 posscore: 1175 sum: 5759 is_answer: False
7. "slate" basescore: 4318 posscore: 1432 sum: 5750 is_answer: True
8. "raile" basescore: 4488 posscore: 1259 sum: 5747 is_answer: False
9. "tiare" basescore: 4501 posscore: 1228 sum: 5729 is_answer: False
10. "raise" basescore: 4440 posscore: 1268 sum: 5708 is_answer: True
11. "tarse" basescore: 4499 posscore: 1209 sum: 5708 is_answer: False
12. "arise" basescore: 4440 posscore: 1266 sum: 5706 is_answer: True
13. "strae" basescore: 4499 posscore: 1189 sum: 5688 is_answer: False
14. "saner" basescore: 4343 posscore: 1336 sum: 5679 is_answer: True
15. "snare" basescore: 4343 posscore: 1330 sum: 5673 is_answer: True
16. "salet" basescore: 4318 posscore: 1352 sum: 5670 is_answer: False
17. "irate" basescore: 4501 posscore: 1168 sum: 5669 is_answer: True
18. "saine" basescore: 4116 posscore: 1539 sum: 5655 is_answer: False
19. "stale" basescore: 4318 posscore: 1332 sum: 5650 is_answer: True
20. "taler" basescore: 4547 posscore: 1095 sum: 5642 is_answer: False
21. "crate" basescore: 4306 posscore: 1332 sum: 5638 is_answer: True
22. "slane" basescore: 4162 posscore: 1475 sum: 5637 is_answer: False
23. "ariel" basescore: 4488 posscore: 1146 sum: 5634 is_answer: False
24. "raine" basescore: 4345 posscore: 1279 sum: 5624 is_answer: False
25. "stoae" basescore: 4355 posscore: 1269 sum: 5624 is_answer: False
26. "trace" basescore: 4306 posscore: 1294 sum: 5600 is_answer: True
27. "later" basescore: 4547 posscore: 1032 sum: 5579 is_answer: True
28. "reast" basescore: 4499 posscore: 1076 sum: 5575 is_answer: False
29. "seral" basescore: 4486 posscore: 1086 sum: 5572 is_answer: False
30. "oater" basescore: 4584 posscore: 986 sum: 5570 is_answer: False

## Keeping in mind follow up word
including followup
1. "soare" basescore: 4523 posscore: 1522 sum: 6045 is_answer: False followup: "clint" 4262
2. "roate" basescore: 4584 posscore: 1251 sum: 5835 is_answer: False followup: "shily" 4166
3. "stare" basescore: 4499 posscore: 1320 sum: 5819 is_answer: True followup: "noily" 4244
4. "sater" basescore: 4499 posscore: 1310 sum: 5809 is_answer: False followup: "noily" 4244
5. "arose" basescore: 4523 posscore: 1243 sum: 5766 is_answer: True followup: "clint" 4262
6. "orate" basescore: 4584 posscore: 1175 sum: 5759 is_answer: False followup: "shily" 4166
7. "slate" basescore: 4318 posscore: 1432 sum: 5750 is_answer: True followup: "irony" 4407
8. "raile" basescore: 4488 posscore: 1259 sum: 5747 is_answer: False followup: "stony" 4378
9. "tiare" basescore: 4501 posscore: 1228 sum: 5729 is_answer: False followup: "sonly" 4441
10. "raise" basescore: 4440 posscore: 1268 sum: 5708 is_answer: True followup: "clout" 4115
11. "tarse" basescore: 4499 posscore: 1209 sum: 5708 is_answer: False followup: "noily" 4244
12. "arise" basescore: 4440 posscore: 1266 sum: 5706 is_answer: True followup: "clout" 4115
13. "strae" basescore: 4499 posscore: 1189 sum: 5688 is_answer: False followup: "noily" 4244
14. "saner" basescore: 4343 posscore: 1336 sum: 5679 is_answer: True followup: "doilt" 4332
15. "snare" basescore: 4343 posscore: 1330 sum: 5673 is_answer: True followup: "doilt" 4332
16. "salet" basescore: 4318 posscore: 1352 sum: 5670 is_answer: False followup: "irony" 4407
17. "irate" basescore: 4501 posscore: 1168 sum: 5669 is_answer: True followup: "sonly" 4441
18. "saine" basescore: 4116 posscore: 1539 sum: 5655 is_answer: False followup: "court" 4365
19. "stale" basescore: 4318 posscore: 1332 sum: 5650 is_answer: True followup: "irony" 4407
20. "taler" basescore: 4547 posscore: 1095 sum: 5642 is_answer: False followup: "noisy" 4205
21. "crate" basescore: 4306 posscore: 1332 sum: 5638 is_answer: True followup: "soily" 4667
22. "slane" basescore: 4162 posscore: 1475 sum: 5637 is_answer: False followup: "rioty" 4525
23. "ariel" basescore: 4488 posscore: 1146 sum: 5634 is_answer: False followup: "stony" 4378
24. "raine" basescore: 4345 posscore: 1279 sum: 5624 is_answer: False followup: "souly" 4362
25. "stoae" basescore: 4355 posscore: 1269 sum: 5624 is_answer: False followup: "drily" 4270
26. "trace" basescore: 4306 posscore: 1294 sum: 5600 is_answer: True followup: "soily" 4667
27. "later" basescore: 4547 posscore: 1032 sum: 5579 is_answer: True followup: "noisy" 4205
28. "reast" basescore: 4499 posscore: 1076 sum: 5575 is_answer: False followup: "noily" 4244
29. "seral" basescore: 4486 posscore: 1086 sum: 5572 is_answer: False followup: "point" 4211
30. "oater" basescore: 4584 posscore: 986 sum: 5570 is_answer: False followup: "shily" 4166