import math
import re

SKILL_ALIASES = {
    "python": "python", "pyhton": "python",
    "java": "java",
    "javascript": "javascript", "javascrpit": "javascript", "js": "javascript",
    "typescript": "typescript", "typescrpit": "typescript",
    "c++": "cpp", "cpp": "cpp",
    "r": "r", "kotlin": "kotlin",
    "machinelearning": "machine_learning", "machine learning": "machine_learning",
    "ml": "machine_learning", "sklearn": "machine_learning",
    "deeplearning": "deep_learning", "deep learning": "deep_learning", "deep-learning": "deep_learning",
    "tensorflow": "tensorflow", "pytorch": "pytorch", "keras": "keras",
    "nlp": "nlp", "bert": "bert", "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "statistics": "statistics", "stats": "statistics",
    "regression": "regression", "clustering": "clustering",
    "data-viz": "data_visualization", "data visualization": "data_visualization",
    "data viz": "data_visualization", "matplotlib": "data_visualization",
    "tableau": "data_visualization", "power-bi": "data_visualization",
    "power bi": "data_visualization", "powerbi": "data_visualization",
    "pandas": "pandas", "numpy": "numpy",
    "react": "react", "reacts": "react", "reactjs": "react",
    "vue": "vue", "vue.js": "vue", "vuejs": "vue",
    "redux": "redux", "tailwind": "tailwind",
    "html/css": "html_css", "html css": "html_css", "html": "html_css", "css": "html_css",
    "jest": "jest", "graphql": "graphql",
    "node.js": "nodejs", "nodejs": "nodejs", "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot", "springboot": "spring_boot",
    "rest api": "rest_api", "rest": "rest_api", "restapi": "rest_api",
    "microservices": "microservices",
    "sql": "sql", "mysql": "mysql", "mysq": "mysql",
    "postgresql": "postgresql", "postgres": "postgresql",
    "mongodb": "mongodb", "redis": "redis",
    "docker": "docker",
    "kubernetes": "kubernetes", "kubernates": "kubernetes", "k8s": "kubernetes",
    "ci/cd": "ci_cd", "cicd": "ci_cd", "ci cd": "ci_cd",
    "aws": "aws",
    "android": "android", "firebase": "firebase",
    "algorithms": "algorithms", "algoritms": "algorithms",
    "data structure": "data_structures", "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    "ui/ux": "ui_ux", "ui ux": "ui_ux", "figma": "figma",
}

resumes = [
    {"id": 1, "name": "Arjun Sharma", "skills": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    {"id": 2, "name": "Priya Nair", "skills": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    {"id": 3, "name": "Rahul Gupta", "skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    {"id": 4, "name": "Sneha Patel", "skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    {"id": 5, "name": "Vikram Singh", "skills": "C++, Algoritms, Data Structure, competitive programming, python"},
    {"id": 6, "name": "Ananya Krishnan", "skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    {"id": 7, "name": "Karan Mehta", "skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    {"id": 8, "name": "Deepika Rao", "skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    {"id": 9, "name": "Aditya Kumar", "skills": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    {"id": 10, "name": "Meera Iyer", "skills": "python, R, statistics, ML, regression, clustering, Power-BI"},
]

job_descriptions = [
    {"id": 1, "company": "Kakao", "role": "ML Engineer", "required_skills": ["Python", "Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", "SQL", "Data Visualization", "NLP", "BERT", "Feature Engineering", "Statistics"]},
    {"id": 2, "company": "Naver", "role": "Backend Engineer", "required_skills": ["Java", "Spring Boot", "MySQL", "PostgreSQL", "Microservices", "Docker", "Kubernetes", "REST API", "CI/CD", "Redis"]},
    {"id": 3, "company": "Line", "role": "Frontend Engineer", "required_skills": ["JavaScript", "React", "Vue", "TypeScript", "REST API", "HTML/CSS", "Node.js", "GraphQL", "Redux", "Jest", "AWS"]},
]

def normalize_and_deduplicate_skills(skills):
    tokens = re.split(r",\s*", skills.lower())
    seen, result = set(), []
    for token in tokens:
        if token in SKILL_ALIASES:
            canonical = SKILL_ALIASES[token]
            if canonical not in seen:
                seen.add(canonical)
                result.append(canonical)
    return result

def build_vocabulary(resumes):
    vocabulary = set()
    for resume in resumes:
        vocabulary.update(normalize_and_deduplicate_skills(resume["skills"]))
    return sorted(list(vocabulary))

def compute_tfidf(resumes, vocabulary):
    tfidf_vectors = []
    total_resumes = len(resumes)
    for resume in resumes:
        skills = normalize_and_deduplicate_skills(resume["skills"])
        tfidf_vector = []
        for skill in vocabulary:
            if skill in skills:
                tf = 1 / len(skills)
                df = sum(1 for r in resumes if skill in normalize_and_deduplicate_skills(r["skills"]))
                idf = math.log(total_resumes / df) if df else 0
                tfidf_vector.append(tf * idf)
            else:
                tfidf_vector.append(0)
        tfidf_vectors.append(tfidf_vector)
    return tfidf_vectors

def build_jd_binary_vector(job_description, vocabulary):
    jd_skills = set()
    for s in job_description["required_skills"]:
        token = s.lower()
        if token in SKILL_ALIASES:
            jd_skills.add(SKILL_ALIASES[token])
    return [1 if skill in jd_skills else 0 for skill in vocabulary]

def compute_cosine_similarity(vector1, vector2):
    dot_product = sum(x * y for x, y in zip(vector1, vector2))
    magnitude1 = math.sqrt(sum(x ** 2 for x in vector1))
    magnitude2 = math.sqrt(sum(x ** 2 for x in vector2))
    if magnitude1 * magnitude2 == 0:
        return 0
    return dot_product / (magnitude1 * magnitude2)

def rank_candidates(job_description, resumes):
    vocabulary = build_vocabulary(resumes)
    tfidf_vectors = compute_tfidf(resumes, vocabulary)
    jd_binary_vector = build_jd_binary_vector(job_description, vocabulary)
    similarities = []
    for i, resume in enumerate(resumes):
        similarity = compute_cosine_similarity(tfidf_vectors[i], jd_binary_vector)
        similarities.append((resume["name"], similarity))
    similarities.sort(key=lambda x: (-x[1], x[0]))
    return similarities[:3]

def main():
    for job_description in job_descriptions:
        print(f"JD-{job_description['id']} — {job_description['company']} ({job_description['role']})")
        ranked_candidates = rank_candidates(job_description, resumes)
        # print(", ".join(f"{c[0]}({round(c[1], 2)})" for c in ranked_candidates))
        print(", ".join(f"{c[0]}({c[1]:.2f})" for c in ranked_candidates))
        print()


if __name__ == "__main__":
    main()
