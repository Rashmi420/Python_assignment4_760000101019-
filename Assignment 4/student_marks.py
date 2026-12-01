def total_marks(marks): return sum(marks)
def average_marks(marks): return sum(marks)/len(marks) if marks else 0
def result(marks): return 'Pass' if marks and all(m >= 33 for m in marks) else 'Fail'
