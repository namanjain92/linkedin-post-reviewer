# LinkedIn Post Reviewer

## Overview
A Python command-line tool that reviews LinkedIn post drafts using the 
Claude AI API by Anthropic. Paste your draft and get structured feedback 
on engagement potential, tone, clarity, and a suggested rewrite.

## Tools Used
- Python
- Anthropic Claude API (claude-opus-4-6)
- python-dotenv for secure API key handling

## How It Works
1. Run main.py in your terminal
2. Paste your LinkedIn post draft
3. Type END on a new line and press Enter
4. Claude reviews the post across three dimensions
5. Get an overall score out of 10 and a suggested rewrite
6. Optionally save the full review to a text file

## Analysis Dimensions
- Engagement Potential: Hook strength, structure, call to action
- Tone and Professionalism: Authenticity, balance, appropriateness
- Clarity and Readability: Message clarity, sentence structure, formatting

## Sample Output
See health_dashboard_review.txt for a sample review of a real LinkedIn 
post draft about a Power BI and Python data analytics project.

## Setup Instructions
1. Clone this repository
2. Install dependencies: pip install anthropic python-dotenv
3. Create a .env file in the project folder with your Anthropic API key:
   ANTHROPIC_API_KEY=your_api_key_here
4. Run: python main.py

## Legal Disclaimer
This tool is intended for personal and educational use only.
The developer assumes no liability for misuse of this tool.

## About
Built as part of a personal portfolio to demonstrate practical AI 
integration using Python and the Anthropic Claude API.
