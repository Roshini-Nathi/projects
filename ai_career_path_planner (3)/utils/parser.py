
def parse_resume(text):
    # Simulated resume parsing logic
    skills = []
    if 'Python' in text:
        skills.append('Python')
    if 'ML' in text:
        skills.append('Machine Learning')
    if 'AWS' in text:
        skills.append('AWS')
    return {
        'skills': skills,
        'experience': '2 years' if '2 years' in text else '3+ years'
    }
