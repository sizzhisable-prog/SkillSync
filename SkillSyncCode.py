Build Skill Matching Engine
from fuzzywuzzy import fuzz

def match_skills(emp_skills, role_skills):
    return fuzz.token_set_ratio(emp_skills, role_skills)

matches = []
for _, emp in employees.iterrows():
    for _, role in roles.iterrows():
        score = match_skills(emp['Skills'], role['RequiredSkills'])
        matches.append({
            'Employee': emp['Name'],
            'Role': role['Role'],
            'MatchScore': score
        })

matches_df = pd.DataFrame(matches)
matches_df = matches_df.sort_values(by='MatchScore', ascending=False)
print(matches_df)


visualize Skill Gaps
import matplotlib.pyplot as plt

avg_scores = matches_df.groupby('Employee')['MatchScore'].mean()
avg_scores.plot(kind='bar', title='Employee Skill Match Average')
plt.ylabel('Match Score')
plt.show()