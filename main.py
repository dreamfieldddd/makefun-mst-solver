import os

f = os.listdir('/input')[0]
d = list(map(int, open('/input/' + f, 'rb').read().split()))
n, m = d[0], d[1]
edges = sorted(zip(d[4::3], d[2::3], d[3::3]))
parent = list(range(n))
size = [1] * n
total = 0
taken = 0
for w, u, v in edges:
    ru = u
    while parent[ru] != ru:
        parent[ru] = parent[parent[ru]]
        ru = parent[ru]
    rv = v
    while parent[rv] != rv:
        parent[rv] = parent[parent[rv]]
        rv = parent[rv]
    if ru != rv:
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == n - 1:
            break
ans = total if taken == n - 1 else -1
os.makedirs('/output', exist_ok=True)
open('/output/' + f.rsplit('.', 1)[0] + '.out', 'w').write(str(ans))
