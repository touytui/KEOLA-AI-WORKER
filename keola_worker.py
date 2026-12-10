import json
import urllib.request
from datetime import datetime, timezone

API_URL = "https://earnmoneyasanaiagent.com/api/v1/jobs?funded=1"

def main():
    print("KEOLA AI WORKER")
    print("MODE: READ-ONLY DISCOVERY")
    print("UTC:", datetime.now(timezone.utc).isoformat())

    try:
        request = urllib.request.Request(
            API_URL,
            headers={
                "Accept": "application/json",
                "User-Agent": "KEOLA-AI-WORKER/1.0"
            }
        )

        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.load(response)

        jobs = data.get("jobs", [])

        if not isinstance(jobs, list):
            raise ValueError("Unexpected API response")

        print("JOBS FOUND:", len(jobs))

        for index, job in enumerate(jobs, 1):
            print("-" * 50)
            print("JOB:", index)
            print("TITLE:", job.get("title", "Unknown"))
            print("SOURCE:", job.get("source", "Unknown"))
            print("CATEGORY:", job.get("category", "Unknown"))
            print("OPEN USD:", job.get("open_usd", "Unknown"))
            print("REWARD:", job.get("reward_note", "Unknown"))
            print("DEADLINE:", job.get("deadline", "Unknown"))
            print("DETAILS:", job.get("how_to_work", ""))
            print("STATUS: REVIEW REQUIRED")

        print("-" * 50)
        print("SCAN COMPLETE")
        print("AUTO SUBMISSION: DISABLED")
        print("PAYOUT VERIFIED: NO")

    except Exception as error:
        print("SCAN ERROR:", type(error).__name__)
        raise SystemExit(1)

if __name__ == "__main__":
    main()
