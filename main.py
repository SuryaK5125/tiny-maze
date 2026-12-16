

import glob
for row in glob.glob('/input/*'):
    dist = {}
    queue = []
    for number, line in enumerate(open(row)):
      for nxt, node in enumerate(line, 2024* number):
        if node in "IS":
           queue.append(nxt)
        dist[nxt] = -(node in "E.")
    for node in queue:
      for nxt in node -2024, node + 2024, node + 1, node -1:
        if dist.get(nxt) == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
    for number, line in enumerate(open(row)):
      for nxt, node in enumerate(line, 2024* number):
        if node in "E":
           print(dist[nxt], file = open('out'.join(row.split('in')), 'a'))