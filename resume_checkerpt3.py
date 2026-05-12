
import math

# ============================================================
# RESUME DATA
# ============================================================
resumes = [
    {"id": "01", "name": "Arjun Sharma",    "raw": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    {"id": "02", "name": "Priya Nair",      "raw": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    {"id": "03", "name": "Rahul Gupta",     "raw": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    {"id": "04", "name": "Sneha Patel",     "raw": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    {"id": "05", "name": "Vikram Singh",    "raw": "C++, Algoritms, Data Structure, competitive programming, python"},
    {"id": "06", "name": "Ananya Krishnan", "raw": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    {"id": "07", "name": "Karan Mehta",     "raw": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    {"id": "08", "name": "Deepika Rao",     "raw": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    {"id": "09", "name": "Aditya Kumar",    "raw": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    {"id": "10", "name": "Meera Iyer",      "raw": "python, R, statistics, ML, regression, clustering, Power-BI"},
]

jds = [
    {"id": "JD-1", "company": "Kakao", "role": "ML Engineer",
     "skills": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization, NLP, BERT, Feature Engineering, Statistics"},
    {"id": "JD-2", "company": "Naver", "role": "Backend Engineer",
     "skills": "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes, REST API, CI/CD, Redis"},
    {"id": "JD-3", "company": "Line",  "role": "Frontend Engineer",
     "skills": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS, Node.js, GraphQL, Redux, Jest, AWS"},
]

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

# ============================================================
# UTILITY: Pretty Dividers
# ============================================================
def header(title, width=70, char="="):
    print(f"\n{char * width}")
    pad = (width - len(title) - 2) // 2
    print(f"{char * pad} {title} {char * pad}")
    print(f"{char * width}")

def subheader(title, width=70):
    print(f"\n  {'─' * (width-4)}")
    print(f"  {title}")
    print(f"  {'─' * (width-4)}")

# ============================================================
# STEP 1 & 2 — NORMALIZE + DEDUPLICATE
# ============================================================
def normalize_skills(raw_string):
    tokens = [t.strip().lower() for t in raw_string.split(",")]
    canonical = []
    seen = set()
    sorted_keys = sorted(SKILL_ALIASES.keys(), key=len, reverse=True)
    discarded = []
    for token in tokens:
        matched = False
        for key in sorted_keys:
            if " " in key and key in token:
                c = SKILL_ALIASES[key]
                if c not in seen:
                    canonical.append(c)
                    seen.add(c)
                matched = True
                break
        if not matched:
            if token in SKILL_ALIASES:
                c = SKILL_ALIASES[token]
                if c not in seen:
                    canonical.append(c)
                    seen.add(c)
            else:
                discarded.append(token)
    return canonical, discarded

header("STEP 1 & 2 — SKILL NORMALIZATION + DEDUPLICATION")
print(f"\n  {'ID':<5} {'Candidate':<20} {'Normalized Skills':<45} {'Discarded'}")
print(f"  {'─'*5} {'─'*20} {'─'*45} {'─'*15}")

for r in resumes:
    skills, discarded = normalize_skills(r["raw"])
    r["skills"] = skills
    disc_str = str(discarded) if discarded else "none"
    skills_str = str(skills)
    print(f"  {r['id']:<5} {r['name']:<20} {skills_str[:44]}")
    if len(skills_str) > 44:
        print(f"  {'':<5} {'':<20} {skills_str[44:]}")
    print(f"  {'':<5} {'':<20} {'Discarded: ' + disc_str}")

# ============================================================
# STEP 3 — VOCABULARY
# ============================================================
vocab = sorted(set(skill for r in resumes for skill in r["skills"]))

header("STEP 3 — SHARED VOCABULARY CONSTRUCTION")
print(f"\n  Total unique skills across all resumes: {len(vocab)}")
print(f"\n  Alphabetically sorted vocabulary:")
for i, skill in enumerate(vocab):
    end = "\n" if (i+1) % 4 == 0 else ""
    print(f"  [{i:02d}] {skill:<25}", end=end)
print()

# ============================================================
# STEP 4 — TF-IDF
# ============================================================
header("STEP 4 — TF-IDF COMPUTATION")

df = {skill: sum(1 for r in resumes if skill in r["skills"]) for skill in vocab}
idf = {skill: math.log(10 / df[skill]) for skill in vocab}

subheader("IDF Values (rarer skill = higher IDF = more unique candidate)")
print(f"\n  {'Skill':<30} {'DF (appears in N resumes)':<28} {'IDF = ln(10/df)'}")
print(f"  {'─'*30} {'─'*28} {'─'*16}")
for skill in vocab:
    print(f"  {skill:<30} {df[skill]:<28} {idf[skill]:.6f}")

subheader("TF-IDF Per Candidate (only non-zero values shown)")
for r in resumes:
    N = len(r["skills"])
    tfidf_vec = []
    for skill in vocab:
        if skill in r["skills"]:
            tf = 1 / N
            val = tf * idf[skill]
        else:
            val = 0.0
        tfidf_vec.append(val)
    r["tfidf"] = tfidf_vec

    nonzero = [(vocab[i], tfidf_vec[i]) for i in range(len(vocab)) if tfidf_vec[i] > 0]
    print(f"\n  {r['name']} (N={N} skills, TF=1/{N}={1/N:.4f})")
    for skill, val in nonzero:
        bar = "█" * int(val * 60)
        print(f"    {skill:<25} {val:.6f}  {bar}")

# ============================================================
# STEP 5 — JD BINARY VECTORS
# ============================================================
def normalize_jd(raw):
    tokens = [t.strip().lower() for t in raw.split(",")]
    result = set()
    sorted_keys = sorted(SKILL_ALIASES.keys(), key=len, reverse=True)
    for token in tokens:
        matched = False
        for key in sorted_keys:
            if " " in key and key in token:
                result.add(SKILL_ALIASES[key])
                matched = True
                break
        if not matched and token in SKILL_ALIASES:
            result.add(SKILL_ALIASES[token])
    return result

header("STEP 5 — JD BINARY VECTORS")
for jd in jds:
    jd_skills = normalize_jd(jd["skills"])
    jd["vector"] = [1 if skill in jd_skills else 0 for skill in vocab]
    jd["normalized_skills"] = jd_skills
    print(f"\n  {jd['id']} — {jd['company']} ({jd['role']})")
    print(f"  Mapped skills: {sorted(jd_skills)}")
    ones = [vocab[i] for i, v in enumerate(jd["vector"]) if v == 1]
    not_in_vocab = [s for s in jd_skills if s not in vocab]
    print(f"  Skills in vocabulary (binary=1): {ones}")
    if not_in_vocab:
        print(f"  Skills NOT in resume vocab (ignored for cosine): {not_in_vocab}")

# ============================================================
# STEP 6 — COSINE SIMILARITY + RANKING
# ============================================================
def cosine(A, B):
    dot    = sum(a * b for a, b in zip(A, B))
    normA  = math.sqrt(sum(a * a for a in A))
    normB  = math.sqrt(sum(b * b for b in B))
    if normA == 0 or normB == 0:
        return 0.0
    return dot / (normA * normB)

header("STEP 6 — COSINE SIMILARITY SCORES (ALL CANDIDATES)")
all_results = {}
for jd in jds:
    scores = []
    for r in resumes:
        sim = cosine(r["tfidf"], jd["vector"])
        matched_skills = [vocab[i] for i in range(len(vocab))
                          if r["tfidf"][i] > 0 and jd["vector"][i] == 1]
        scores.append({"name": r["name"], "score": sim, "matched": matched_skills})
    scores.sort(key=lambda x: (-round(x["score"], 10), x["name"]))
    all_results[jd["id"]] = scores

    print(f"\n  {jd['id']} — {jd['company']} ({jd['role']})")
    print(f"  {'Rank':<6} {'Candidate':<20} {'Score':<10} {'Matched Skills'}")
    print(f"  {'─'*6} {'─'*20} {'─'*10} {'─'*30}")
    for rank, s in enumerate(scores, 1):
        tag = "  TOP 3 ✓" if rank <= 3 else ""
        print(f"  {'#'+str(rank):<6} {s['name']:<20} {s['score']:.4f}    {s['matched']}{tag}")

# ============================================================
# FINAL ANSWER — CLEAN OUTPUT
# ============================================================
header("FINAL ANSWER — SUBMISSION READY", char="*")
for jd in jds:
    scores = all_results[jd["id"]]
    top3 = scores[:3]
    print(f"\n  {jd['id']} — {jd['company']} ({jd['role']})")
    result = ", ".join(f"{s['name']}({s['score']:.2f})" for s in top3)
    print(f"  {result}")

header("ANALYSIS SUMMARY", char="-")
print("""
  WHY THESE CANDIDATES WON:

  JD-1 Kakao ML Engineer:
    -> Sneha Patel   : TensorFlow + Keras + NLP + BERT are RARE skills (high IDF)
                       giving her a big TF-IDF boost over others
    -> Karan Mehta   : Machine Learning + Feature Engineering + Data Visualization
                       all match, solid spread of ML skills
    -> Arjun Sharma  : Python + Machine Learning + SQL + Deep Learning match,
                       but numpy/pandas don't appear in JD so score is lower

  JD-2 Naver Backend Engineer:
    -> Rahul Gupta   : Perfect backend match — Java, Spring Boot, MySQL,
                       Microservices, Docker, Kubernetes = 6/10 required skills
    -> Ananya Krishnan: PostgreSQL + CI/CD matches but mostly frontend otherwise
    -> Deepika Rao   : REST API + Java match, but Android skills don't help here

  JD-3 Line Frontend Engineer:
    -> Aditya Kumar  : React + TypeScript + GraphQL + Redux + NodeJS + Jest
                       — 6 direct hits, all high-value frontend skills
    -> Priya Nair    : JavaScript + React + NodeJS + REST API + HTML/CSS
                       — strong classic frontend stack
    -> Ananya Krishnan: JavaScript + Vue + AWS match, but flask/postgresql dilute score
""")
print("=" * 70)