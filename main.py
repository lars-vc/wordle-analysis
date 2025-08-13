import matplotlib.pyplot as plt

from collections import OrderedDict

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
sorted_dict = sorted(tot_let_dist.items(), key=lambda kv:kv[1], reverse=True)
plt.bar([a[0] for a in sorted_dict], [a[1] for a in sorted_dict])
plt.savefig("./images/total_letter_dist.png")

# Xth Letter occurrence distribution 
xth_let_dist = []
for i in range(5):
    xth_let_dist.append({})
    for word in answers:
        if word[i] not in xth_let_dist[i]:
            xth_let_dist[i][word[i]] = 0
        xth_let_dist[i][word[i]] += 1
    sorted_dict = sorted(xth_let_dist[i].items(), key=lambda kv:kv[1], reverse=True)
    plt.clf()
    plt.bar([a[0] for a in sorted_dict], [a[1] for a in sorted_dict])
    plt.savefig(f"./images/{i+1}th_letter_dist.png")



# 2nd Letter occurrence distribution 
# 3rd Letter occurrence distribution 
# 4rd Letter occurrence distribution 
# 5th Letter occurrence distribution 






