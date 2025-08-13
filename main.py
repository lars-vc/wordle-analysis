import matplotlib.pyplot as plt

def sort_dict(dict, reverse=True):
    return sorted(dict.items(), key=lambda kv:kv[1], reverse=reverse)

# Read input
answers = []
with open("answers.txt", "r") as file:
    line = file.readline()
    while line != "":
        answers.append(line.strip())
        line = file.readline()

legal = []
with open("legalwords.txt", "r") as file:
    line = file.readline()
    while line != "":
        legal.append(line.strip())
        line = file.readline()
    
tot_let_dist = {}
for word in answers:
    for letter in word:
        if letter not in tot_let_dist:
            tot_let_dist[letter] = 0
        tot_let_dist[letter] += 1

# Total Letter occurrence distribution 
sorted_dict = sort_dict(tot_let_dist)
plt.bar([a[0] for a in sorted_dict], [a[1] for a in sorted_dict])
plt.title("total letter occurrence distribution")
plt.savefig("./images/total_letter_dist.png")

# Xth Letter occurrence distribution 
xth_let_dist = []
for i in range(5):
    xth_let_dist.append({})
    for word in answers:
        if word[i] not in xth_let_dist[i]:
            xth_let_dist[i][word[i]] = 0
        xth_let_dist[i][word[i]] += 1
    sorted_dict = sort_dict(xth_let_dist[i])
    plt.clf()
    plt.bar([a[0] for a in sorted_dict], [a[1] for a in sorted_dict])
    plt.title(f"{i+1}th letter occurrence distribution")
    plt.savefig(f"./images/{i+1}th_letter_dist.png")



# Best starter word based on amount of letter matches AND positioning

legal_nodup_let = [[x,0,0,False,0, ""] for x in legal if len(set(x)) == len(x)] # filter out legal words with duplicate letters because they are less useful
for tup in legal_nodup_let:
    wordscore = 0
    for letter in tup[0]:
        wordscore += tot_let_dist[letter]
    tup[1] = wordscore

print("Best words purely on letter occurrence")
sorted_list = sorted(legal_nodup_let, key=lambda kv:kv[1], reverse=True)
for i in range(30):
    print(f"{i+1}. \"{sorted_list[i][0]}\" score: {sorted_list[i][1]}")

for tup in legal_nodup_let:
    wordscore = 0
    for (i,letter) in enumerate(tup[0]):
        if letter in xth_let_dist[i]: # letter can not occur in position
            wordscore += xth_let_dist[i][letter]
    tup[2] = wordscore

for tup in legal_nodup_let:
    if tup[0] in answers:
        tup[3] = True
print()
print("Best words on letter occurrence within position sorted on posscore")
sorted_list = sorted(legal_nodup_let, key=lambda kv:kv[2], reverse=True)
for i in range(30):
    print(f"{i+1}. \"{sorted_list[i][0]}\" basescore: {sorted_list[i][1]} posscore: {sorted_list[i][2]} sum: {sorted_list[i][1]+sorted_list[i][2]} is_answer: {sorted_list[i][3]}")

print()
print("Best words on letter occurrence within position sorted on sum")
sorted_list = sorted(legal_nodup_let, key=lambda kv:kv[2]+kv[1], reverse=True)
for i in range(30):
    print(f"{i+1}. \"{sorted_list[i][0]}\" basescore: {sorted_list[i][1]} posscore: {sorted_list[i][2]} sum: {sorted_list[i][1]+sorted_list[i][2]} is_answer: {sorted_list[i][3]}")


def followup_word(starter):
    return [x for x in legal_nodup_let if all(l not in starter for l in x[0])]

def followup_bestword(starter):
    follow = followup_word(starter)
    return sorted(follow, key=lambda kv:kv[2]+kv[1], reverse=True)[0]

# print()
# print("Best followups on soare")
# follow = followup_word("soare")
# sorted_list = sorted(follow, key=lambda kv:kv[2], reverse=True)
# for i in range(30):
#     print(f"{i+1}. \"{sorted_list[i][0]}\" basescore: {sorted_list[i][1]} posscore: {sorted_list[i][2]} sum: {sorted_list[i][1]+sorted_list[i][2]} is_answer: {sorted_list[i][3]}")


for tup in legal_nodup_let:
    bestfollow = followup_bestword(tup[0])
    tup[4] = bestfollow[1] + bestfollow[2]
    tup[5] = bestfollow[0]

print()
print("including followup")
sorted_list = sorted(legal_nodup_let, key=lambda kv:kv[2]+kv[1], reverse=True)
for i in range(30):
    print(f"{i+1}. \"{sorted_list[i][0]}\" basescore: {sorted_list[i][1]} posscore: {sorted_list[i][2]} sum: {sorted_list[i][1]+sorted_list[i][2]} is_answer: {sorted_list[i][3]} followup: \"{sorted_list[i][5]}\" {sorted_list[i][4]}")
