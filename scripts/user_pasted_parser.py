#!/usr/bin/env python3
"""
user_pasted_parser.py

Extracts key job details from raw text copied and pasted from job portals.
"""

import re
import json
import sys
from typing import Dict, List, Any

def parse_job_text(text: str, url: str) -> Dict[str, Any]:
    # Basic normalization
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    normalized_text = "\n".join(lines)
    
    # Placeholder extraction using regex (can be extended with LLM logic later)
    # Extract Title & Company (usually on the first few lines of a selection)
    title = "Unknown Title"
    company = "Unknown Company"
    if len(lines) >= 1:
        title = lines[0]
    if len(lines) >= 2:
        company = lines[1]
        
    # Extract Work Arrangement
    work_arrangement = "Unknown"
    if re.search(r'(?i)\bhybrid\b', normalized_text):
        work_arrangement = "Hybrid"
    elif re.search(r'(?i)\bremote\b|\bwork from home\b|\bwfh\b', normalized_text):
        work_arrangement = "Remote"
    elif re.search(r'(?i)\bon-site\b|\bonsite\b|\bin-office\b|\boffice-based\b', normalized_text):
        work_arrangement = "On-site"
        
    # Extract Salary
    salary = "Not specified"
    salary_match = re.search(r'(SGD|S\$|\$)\s*([\d,]+)\s*-\s*(SGD|S\$|\$)?\s*([\d,]+)', normalized_text)
    if salary_match:
        salary = salary_match.group(0)
        
    # Extract Skills / Requirements (search for keywords followed by bullet points or list items)
    skills = []
    requirements_section = False
    for line in lines:
        if re.search(r'(?i)\b(requirements|skills|qualifications|what you need|experience required)\b', line):
            requirements_section = True
            continue
        if requirements_section:
            # If we hit another heading, stop extracting skills
            if re.search(r'(?i)\b(about|benefits|responsibilities|role|job description|what we offer)\b', line) and len(skills) > 0:
                break
            # Extract bullet points
            if line.startswith(('-', '*', '•', '1.', '2.', '3.')):
                skills.append(re.sub(r'^[-\*•\d\.\s]+', '', line))
            elif len(skills) > 10:  # Cap list
                break

    return {
        "title": title,
        "company": company,
        "url": url,
        "work_arrangement": work_arrangement,
        "salary": salary,
        "skills": skills[:15],
        "description": normalized_text[:1000] + ("..." if len(normalized_text) > 1000 else "")
    }

def main():
    if len(sys.argv) < 2:
        print("Usage: python user_pasted_parser.py <path_to_txt_file> <job_url>")
        sys.exit(1)
        
    file_path = sys.argv[1]
    url = sys.argv[2] if len(sys.argv) > 2 else "https://example.com"
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        parsed = parse_job_text(content, url)
        print(json.dumps(parsed, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e)}))

if __name__ == "__main__":
    main()
