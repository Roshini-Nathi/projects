job_score_map = {
    "data scientist": 0.1,
    "software engineer": 0.3,
    "teacher": 0.5,
    "driver": 0.9,
    "accountant": 0.85,
    "unknown": 0.7
}

def get_automation_score(job_title):
    return job_score_map.get(job_title.lower(), 0.7)
