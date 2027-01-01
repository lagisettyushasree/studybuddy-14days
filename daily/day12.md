
# Day 12 – Introduction to n8n

## 1. Introduction

Today I learned about n8n, a visual workflow automation platform used to connect applications, APIs and AI models.

It allows users to create workflows using connected nodes with little or no code.

## 2. Concepts Learned

### What is n8n?
n8n is a node-based workflow automation platform that connects different applications and automates tasks.

### Triggers
Triggers start a workflow.

Examples:
- Manual Trigger
- Schedule Trigger
- Webhook
- Chat Trigger

### Action Nodes
Action nodes perform tasks after a workflow starts.

Examples:
- HTTP Request
- Edit Fields
- IF
- Merge
- Code

### JSON Data
JSON is a data format used to exchange information between nodes.

Example:
{
  "title": "Introduction to Python",
  "extract": "Python is a programming language."
}

### Expressions
Expressions help access and transform data from previous nodes.

Examples:
- {{ $json.title }}
- {{ $json.extract }}
- {{ $json.extract.slice(0, 800) }}

### Credentials
Credentials securely store API keys and authentication information.

## 3. Practical Implementation

Built a four-node workflow:

1. Manual Trigger
2. HTTP Request
3. Edit Fields
4. Basic LLM Chain

Connected a Groq Chat Model to the Basic LLM Chain.

## 4. Workflow Description

- Manual Trigger starts the workflow.
- HTTP Request fetches a Wikipedia article.
- Edit Fields extracts the title and article text.
- Basic LLM Chain generates three study bullet points using Groq.

## 5. Project Output

Created a StudyBuddy Wikipedia AI Summary workflow.

The workflow successfully fetches Wikipedia information and generates three simple study points using an LLM.

## 6. Key Learnings

- Understanding visual workflow automation.
- Connecting APIs using HTTP Request.
- Working with JSON data.
- Using expressions to extract information.
- Connecting LLMs using Groq credentials.
- Building AI workflows without writing a complete Python program.

## 7. Technologies Used

- n8n
- Node.js
- Wikipedia REST API
- Groq
- JSON
- LangChain concepts

## 8. GitHub

Project: StudyBuddy – 14 Days AI Agents Challenge

Workflow: n8n/day12-intro-workflow.json
## Workflow URL

http://localhost:5678/workflow/PH9qfFDrtZtkpGif