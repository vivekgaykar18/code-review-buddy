def ClassAverage(scoreList):
    if not scoreList:
        return 0.0
    totalScore = 0
    for currentScore in scoreList:
        totalScore += currentScore
    return totalScore / len(scoreList)
