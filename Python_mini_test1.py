'''Python MINI_Test1
1. Grade calculator (10 min)
# if, elif
Write a function get_grade(marks) that takes a score and returns:
A+ if marks >= 90, A if >= 80, B if >= 70, C if >= 60, D if >= 50, F otherwise.
Test with: 95, 82, 71, 55, 45. Print the grade for each
# Expected: 95 → A+ | 82 → A | 71 → B | 55 → D | 45 → F
HINT: if/elif chain. Strictest condition first (>= 90). The else catches everything below 50
qvy-tbsw-twr'''

def get_grade(marks):
          if marks >= 90 and marks <= 100:
                    return 'A+'
          elif marks >= 80:
                    return 'A'
          elif marks >= 70:
                    return 'B'
          elif marks >= 60:
                    return 'C'
          elif marks >= 50:
                    return 'D'
          else:
                    return 'F'
marks = float(input("Enter marks: "))
get_grade(marks)

''' 2. Internship eligibility filter [10 min] - and, or, not, in
A company offers internships with these rules:
(a) CGPA >= 7.0 AND no active backlogs, OR
(b) CGPA >= 6.5 AND has at least 3 GitHub projects
Also: "CSE" or "IT" branch students get priority.
Write is_eligible(cgpa, backlogs, projects, branch) and test with 4 different profiles
Expected: (7.5, 0, 1, CSE) → True | (6.8, 1, 4, MECH) → True | (6.2, 0, 1, IT) → False
HINT: Combine (a) and (b) with 'or'. Use 'in' to check branch against a set. Use 'not' for backlog check'''


def is_eligible(cgpa, backlogs, projects, branch):
            if cgpa >= 7.0 and backlogs == 0 or cgpa >= 6.5 and projects >= 3:
                        return True
            return False
print(is_eligible(7.5, 0, 1, 'CSE'))
print(is_eligible(6.8, 1, 4, 'MECH'))
print(is_eligible(6.2, 0, 1, 'IT'))
