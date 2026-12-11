import os
from bisect import bisect_right

name = os.listdir('/input')[0]
nums = list(map(int, open('/input/' + name, 'rb').read().split()))
pos = 1
answers = []

for _ in range(nums[0]):
    n, cap = nums[pos], nums[pos + 1]
    pos += 2
    items = []
    total_w = 0
    total_v = 0
    for _ in range(n):
        w, v = nums[pos], nums[pos + 1]
        pos += 2
        if w <= cap and v > 0:
            items.append((w, v))
            total_w += w
            total_v += v
    if not items:
        answers.append('0')
        continue
    if total_w <= cap:
        answers.append(str(total_v))
        continue
    m = len(items)
    eff = min(cap, total_w)
    if m * eff <= 2_000_000 and (eff <= total_v or m * total_v > 2_000_000):
        dp = [0] * (eff + 1)
        for w, v in items:
            if w <= eff:
                dp[w:] = list(map(max, dp[w:], [x + v for x in dp[:eff + 1 - w]]))
        answers.append(str(dp[eff]))
    elif m * total_v <= 2_000_000:
        inf = total_w + 1
        dp = [inf] * (total_v + 1)
        dp[0] = 0
        for w, v in items:
            dp[v:] = list(map(min, dp[v:], [x + w for x in dp[:total_v + 1 - v]]))
        best = total_v
        while dp[best] > cap:
            best -= 1
        answers.append(str(best))
    else:
        half = m // 2
        left = [(0, 0)]
        for w, v in items[:half]:
            left += [(lw + w, lv + v) for lw, lv in left if lw + w <= cap]
        right = [(0, 0)]
        for w, v in items[half:]:
            right += [(rw + w, rv + v) for rw, rv in right if rw + w <= cap]
        right.sort()
        rw_list = []
        rv_list = []
        best_v = -1
        for rw, rv in right:
            if rv > best_v:
                rw_list.append(rw)
                rv_list.append(rv)
                best_v = rv
        best = 0
        for lw, lv in left:
            j = bisect_right(rw_list, cap - lw) - 1
            if j >= 0 and lv + rv_list[j] > best:
                best = lv + rv_list[j]
        answers.append(str(best))

os.makedirs('/output', exist_ok=True)
with open('/output/' + name[:-3] + '.out', 'w') as fh:
    fh.write('\n'.join(answers) + '\n')
