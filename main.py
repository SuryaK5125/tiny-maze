import glob
dist = {}
rows = []
for number, line in enumerate(open(glob.glob('/input/*')[0])):
  for value, argv in enumerate(line, 2020 * number):
    if argv == 'E':
      rows.append(value)
    dist[value] = -(argv in '.S')
for node in rows:
  for nxt in node + 2020, node - 2020, node + 1, node - 1:
    if dist.get(nxt) == -1:
      dist[nxt] = dist[node] + 1
      rows.append(nxt)
for number, line in enumerate(open(glob.glob('/input/*')[0])):
  for value, argv in enumerate(line, 2020 * number):
    if argv == 'S':
      print(dist[value], file=open(glob.glob('/input/*')[0].replace('in', 'out'), 'a'))
