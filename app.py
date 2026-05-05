from pathlib import Path

from flask import Flask, render_template

from main import load_data, extract_keywords, rank_candidates

app = Flask(__name__)

BASE_PATH = Path(__file__).resolve().parent
RESUME_FILE = BASE_PATH / "resumes.csv"
JOB_FILE = BASE_PATH / "job_description.txt"
OUTPUT_FILE = BASE_PATH / "screened_candidates.csv"


@app.route("/")
def index():
    resumes_df, job_description = load_data(str(RESUME_FILE), str(JOB_FILE))
    required_keywords, preferred_experience = extract_keywords(job_description)
    ranked_df = rank_candidates(resumes_df, required_keywords, preferred_experience)

    ranked_df.to_csv(str(OUTPUT_FILE), index=False)

    top_candidates = ranked_df.head(20).to_dict(orient="records")
    return render_template(
        "index.html",
        job_description=job_description,
        required_keywords=sorted(required_keywords),
        preferred_experience=preferred_experience,
        candidates=top_candidates,
        output_file=OUTPUT_FILE.name,
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
