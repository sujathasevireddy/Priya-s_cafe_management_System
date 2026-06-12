Stud_details={
    'Name':'Sujatha Sevireddy',
    'Age':20,
    'DOB':7-9-2006,
    'Date of joining':27-4-2026,
    'Role':'Python AI intern',
    'Batch_type':'Summer',
    'CGPA':8.38,
    'Location':'Nagari',
    'Amount':5000,
    # 'Skills':{'Python','SQL','Git','Python','AI','Git'}
}
print(Stud_details['Amount'])
print(Stud_details['Role'][-2:])
print(Stud_details.update({'Skills':{'Python','SQL','Git','Python','AI','Git'}}))
print(Stud_details.update({
    ('Intern ID','Roll No'):['2612898','24F65A0519']
    }))
print(Stud_details)
print("Intern student Management")
for i in range(2):
    print(i+1)
Stud_dict={}
Stud_dict['Name']=input("Enter your name:")
Stud_dict['CGPA']=float(input("Enter your cgpa:"))
Stud_dict['Location']=str(input("Enter your location:"))
print(Stud_dict)
Projects=[]
p1=input('Enter your project1 name:')
p2=input('Enter your project2 name:')
Projects.append(p1)
Projects.append(p2)
# Projects.extend(p1,p2)
print(Projects)
Stud_dict['projects']=Projects
skills=set(input("Enter skills separated by space").split())
print(skills)
Stud_dict['skills']=skills
Stud_dict['Roll No']=12234
