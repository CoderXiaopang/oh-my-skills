---
name: code-reviewer
description: Comprehensive code review and project analysis skill. Use when users request code review, project analysis, optimization suggestions, architecture review, or want feedback on their codebase. Triggers on requests like "review my code", "analyze my project", "suggest improvements", "optimize my codebase", or "give me feedback on this project".
---

# Code Reviewer

## Overview

Perform comprehensive code reviews and project analysis, providing actionable feedback on code quality, architecture, performance, security, and best practices. Generate detailed markdown reports with categorized findings and prioritized recommendations.

## Review Workflow

### 1. Project Discovery

First, understand the project structure and technology stack:

```bash
# Navigate to project root
cd /path/to/project

# Examine directory structure
find . -type f -name "*.py" -o -name "*.js" -o -name "*.java" -o -name "*.go" -o -name "*.ts" -o -name "*.jsx" -o -name "*.tsx" | head -50

# Identify configuration files
ls -la | grep -E "(package\.json|requirements\.txt|go\.mod|pom\.xml|Cargo\.toml|pyproject\.toml|tsconfig\.json)"

# Check for README and documentation
find . -maxdepth 2 -iname "readme*" -o -iname "contributing*" -o -iname "architecture*"
```

### 2. Initial Assessment

Determine project scope:
- **Project type**: Web app, library, CLI tool, microservice, etc.
- **Tech stack**: Languages, frameworks, databases
- **Size**: Number of files, lines of code
- **Purpose**: Read README or ask user for clarification

### 3. Multi-Dimensional Analysis

Review the codebase across these dimensions:

#### A. Code Quality
- **Readability**: Naming conventions, code organization, documentation
- **Maintainability**: Code duplication, complexity, modularity
- **Consistency**: Style guide adherence, patterns usage
- **Error Handling**: Try-catch blocks, validation, edge cases

#### B. Architecture & Design
- **Structure**: Separation of concerns, layering, modularity
- **Design Patterns**: Appropriate pattern usage, anti-patterns
- **Dependencies**: Coupling, dependency injection, circular dependencies
- **Scalability**: Architecture bottlenecks, horizontal/vertical scaling considerations

#### C. Performance
- **Algorithms**: Time/space complexity, optimization opportunities
- **Database Queries**: N+1 problems, indexing, query optimization
- **Caching**: Cache strategies, memoization opportunities
- **Resource Management**: Memory leaks, connection pooling, lazy loading

#### D. Security
- **Input Validation**: SQL injection, XSS, CSRF vulnerabilities
- **Authentication/Authorization**: Token management, access control
- **Data Protection**: Sensitive data handling, encryption
- **Dependencies**: Known vulnerabilities in third-party packages

#### E. Best Practices
- **Testing**: Test coverage, test quality, testing strategies
- **Documentation**: Code comments, API docs, README completeness
- **Version Control**: Git practices, commit messages, branching strategy
- **DevOps**: CI/CD, deployment, monitoring, logging

#### F. Type System & Contracts (if applicable)
- **Type Safety**: Type annotations, type checking coverage
- **Interface Design**: API contracts, type definitions
- **Null Safety**: Handling of optional values

### 4. Code Sampling Strategy

For large projects, use intelligent sampling:

```python
# Sample key files based on importance:
# 1. Entry points (main.py, index.js, app.py)
# 2. Core business logic
# 3. API/route handlers
# 4. Database models/repositories
# 5. Utility/helper functions
# 6. Configuration files
# 7. Recently modified files (git log)
```

### 5. Generate Report

Create a structured markdown report using the template in `assets/review_template.md`.

## Analysis Scripts

### Automated Code Analysis

Use `scripts/analyze_project.py` to gather metrics:

```bash
python scripts/analyze_project.py /path/to/project
```

This script provides:
- Lines of code count by language
- File structure overview
- Complexity metrics
- Dependency analysis
- Common anti-pattern detection

### Language-Specific Linters

Run appropriate linters based on detected languages:

```bash
# Python
pylint **/*.py
flake8 .
mypy .

# JavaScript/TypeScript
eslint .
tsc --noEmit

# Go
go vet ./...
golangci-lint run
```

## Review Checklist

Use `references/review_checklist.md` as a systematic guide for comprehensive reviews.

## Output Format

Generate report in markdown format with:

1. **Executive Summary**: High-level overview and key findings
2. **Project Overview**: Tech stack, structure, purpose
3. **Findings by Category**: Organized by severity and category
4. **Priority Recommendations**: Top 5-10 actionable improvements
5. **Detailed Analysis**: Section-by-section breakdown
6. **Positive Highlights**: What the project does well
7. **Next Steps**: Suggested action plan

Severity levels:
- 🔴 **Critical**: Security vulnerabilities, major bugs, data loss risks
- 🟠 **High**: Performance issues, architectural problems, maintainability concerns
- 🟡 **Medium**: Code quality issues, minor bugs, missing tests
- 🟢 **Low**: Style inconsistencies, documentation gaps, minor optimizations
- 💡 **Suggestion**: Nice-to-have improvements, future considerations

## Example Usage

**User request**: "Review my Python Flask API project"

**Response flow**:
1. Navigate to project directory
2. Run `analyze_project.py` for metrics
3. Review key files (app.py, models/, routes/, config.py)
4. Check requirements.txt for dependency issues
5. Run pylint/flake8 if available
6. Analyze database queries and API design
7. Check for security issues (SQL injection, XSS, secrets in code)
8. Generate comprehensive markdown report
9. Save report to `/mnt/user-data/outputs/code_review_report.md`
10. Present report to user

## Tips for Effective Reviews

- **Be Specific**: Reference exact file names, line numbers, and code snippets
- **Be Constructive**: Suggest solutions, not just problems
- **Prioritize**: Focus on high-impact issues first
- **Context Matters**: Consider project maturity, team size, timeline
- **Balance**: Acknowledge good practices alongside issues
- **Actionable**: Every finding should have a clear next step
