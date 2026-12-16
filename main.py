

import glob
for row in glob.glob('/input/*'):
    dist = {}
    rows = []
    for number, line in enumerate(open(row)):
      for nxt, node in enumerate(line, 2024* number):
        if node in "E":
         rows.append(nxt)
        dist[nxt] = -(node in "S.")
    for node in rows:
      for nxt in node + 1, node + 2024, node -2024, node -1:
        if dist.get(nxt) == -1:
         dist[nxt] = dist[node] + 1
         rows.append(nxt)
    for number, line in enumerate(open(row)):
      for nxt, node in enumerate(line, 2024* number):
        if node in "S":
         print(dist[nxt], file = open('out'.join(row.split('in')), 'a'))