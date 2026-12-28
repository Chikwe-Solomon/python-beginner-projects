scores = [75, 40, 90, 120, 55, 30, 85, -999, 60]

pass_count = 0
fail_count = 0
total_score = 0
valid_count = 0

for score in scores:
    if score == -999:
        break
    if score > 100 or score < 0:
        continue
    if score >= 50:
        pass_count += 1
    else:
        fail_count += 1
    total_score += score
    valid_count += 1

average = total_score / valid_count if valid_count > 0 else 0

print("Passes:", pass_count)
print("Failures:", fail_count)
print("Total score:", total_score)
print("Valid scores:", valid_count)
print("Average score:", average)