# LogLens

A command-line tool that analyzes web server access logs and summarizes
traffic, popular pages, and error rates.

## Features
- Parses Apache/Nginx-style access logs
- Top IPs and top requested paths
- Status code breakdown and error rate
- Gracefully skips malformed lines

## Installation
    git clone <your-repo-url>
    cd loglens
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt

## Usage
    python -m src.cli data/sample.log
    python -m src.cli data/sample.log --top 3
    python -m src.cli data/sample.log --status 404

## Example Output
(paste your real output here)

## Project Structure
(brief description of each module)

## Running Tests
    pytest

## What I Learned
(2-3 sentences, in your own words)

## Future Improvements
- Requests-per-hour chart with Matplotlib
- Detect suspicious IPs (too many 404s)
