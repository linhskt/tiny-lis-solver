import os, bisect
for file in os.scandir(os.environ.get('MAKEFUN_INPUT_DIR', '/input')):
  out = open(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output') + '/' + file.name[:-2] + 'out', 'w')
  for line in list(open(file))[2::2]:
    rows = []
    for value in [int(token) for token in line.split()]:
        start = bisect.bisect(rows, value-1)
        rows[start:start + 1] = value,
    print(len(rows), file = out)