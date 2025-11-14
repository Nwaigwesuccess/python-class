
students = {
    "success" : (85, 70),
    "drake" : (20,70),
    "ada": (30,65),
}
average_score = {}
# for score in students.values():
#     # for i in score : 
#     # average_score += i
#     average_score = sum(score) / len(score)
# #     print(average_score)
# for key, value in students.items():
#     for score in value:
#     average _ score = sum (score) / len(score)
#     print(average _ score)

# for key, score in students.items():
#     hightest_average  = sum(score) / len(score)
#     average_score.append(hightest_average)

#     for average = = average_score:
for name, scores in students.items():
    average = sum(scores) / len(scores)
    average_score[name] = average

    hightest_average = max(average_score, key=average_score.get)
    print(f"student with the highiest score{average_score[hightest_average]} is {hightest_average}")