Student_Skills = {'python', 'SQL', 'AI'}
job_requirements = {'python', 'Git', 'SQL'}
matched = Student_Skills & job_requirements
score = (len(matched) / len(job_requirements)) * 100
print("Matched Skills:", matched)
print("ATS Score:", score, "%")