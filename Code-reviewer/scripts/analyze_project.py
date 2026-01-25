#!/usr/bin/env python3
"""
Project Analysis Script
Analyzes a codebase and generates comprehensive metrics.
"""

import os
import sys
from pathlib import Path
from collections import defaultdict
import json


def count_lines(filepath):
    """Count lines of code, excluding empty lines and comments."""
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
            total = len(lines)
            code = sum(1 for line in lines if line.strip() and not line.strip().startswith('#'))
            return total, code
    except Exception:
        return 0, 0


def get_file_extension(filepath):
    """Get normalized file extension."""
    return Path(filepath).suffix.lower()


def analyze_project(project_path):
    """Analyze project structure and generate metrics."""
    project_path = Path(project_path).resolve()
    
    if not project_path.exists():
        print(f"Error: Path {project_path} does not exist")
        sys.exit(1)
    
    # Initialize metrics
    metrics = {
        'total_files': 0,
        'total_lines': 0,
        'total_code_lines': 0,
        'languages': defaultdict(lambda: {'files': 0, 'lines': 0, 'code_lines': 0}),
        'directories': defaultdict(int),
        'largest_files': [],
    }
    
    # Language extensions mapping
    language_map = {
        '.py': 'Python',
        '.js': 'JavaScript',
        '.jsx': 'JavaScript/React',
        '.ts': 'TypeScript',
        '.tsx': 'TypeScript/React',
        '.java': 'Java',
        '.go': 'Go',
        '.rs': 'Rust',
        '.c': 'C',
        '.cpp': 'C++',
        '.h': 'C/C++ Header',
        '.cs': 'C#',
        '.rb': 'Ruby',
        '.php': 'PHP',
        '.swift': 'Swift',
        '.kt': 'Kotlin',
        '.html': 'HTML',
        '.css': 'CSS',
        '.scss': 'SCSS',
        '.vue': 'Vue',
        '.sql': 'SQL',
        '.sh': 'Shell',
        '.yaml': 'YAML',
        '.yml': 'YAML',
        '.json': 'JSON',
        '.xml': 'XML',
        '.md': 'Markdown',
    }
    
    # Directories to skip
    skip_dirs = {'.git', 'node_modules', '__pycache__', 'venv', 'env', 
                 '.pytest_cache', 'dist', 'build', 'target', '.idea', '.vscode'}
    
    # Walk through project
    for root, dirs, files in os.walk(project_path):
        # Filter out skip directories
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        
        # Count directory depth
        rel_path = Path(root).relative_to(project_path)
        depth = len(rel_path.parts) if str(rel_path) != '.' else 0
        metrics['directories'][depth] += 1
        
        for file in files:
            filepath = Path(root) / file
            ext = get_file_extension(file)
            
            # Skip non-code files
            if ext not in language_map:
                continue
            
            metrics['total_files'] += 1
            total_lines, code_lines = count_lines(filepath)
            
            metrics['total_lines'] += total_lines
            metrics['total_code_lines'] += code_lines
            
            # Update language stats
            lang = language_map[ext]
            metrics['languages'][lang]['files'] += 1
            metrics['languages'][lang]['lines'] += total_lines
            metrics['languages'][lang]['code_lines'] += code_lines
            
            # Track largest files
            rel_filepath = filepath.relative_to(project_path)
            metrics['largest_files'].append({
                'path': str(rel_filepath),
                'lines': total_lines,
                'code_lines': code_lines
            })
    
    # Sort largest files
    metrics['largest_files'] = sorted(
        metrics['largest_files'], 
        key=lambda x: x['code_lines'], 
        reverse=True
    )[:20]
    
    return metrics


def print_metrics(metrics):
    """Print formatted metrics."""
    print("\n" + "="*60)
    print("PROJECT ANALYSIS REPORT")
    print("="*60)
    
    print(f"\n📊 OVERVIEW")
    print(f"   Total Files: {metrics['total_files']}")
    print(f"   Total Lines: {metrics['total_lines']:,}")
    print(f"   Code Lines: {metrics['total_code_lines']:,}")
    print(f"   Comment/Blank: {metrics['total_lines'] - metrics['total_code_lines']:,}")
    
    print(f"\n📁 DIRECTORY STRUCTURE")
    for depth in sorted(metrics['directories'].keys()):
        print(f"   Level {depth}: {metrics['directories'][depth]} directories")
    
    print(f"\n💻 LANGUAGES")
    sorted_langs = sorted(
        metrics['languages'].items(), 
        key=lambda x: x[1]['code_lines'], 
        reverse=True
    )
    for lang, stats in sorted_langs:
        percentage = (stats['code_lines'] / metrics['total_code_lines'] * 100) if metrics['total_code_lines'] > 0 else 0
        print(f"   {lang:20} {stats['files']:4} files  {stats['code_lines']:8,} lines  ({percentage:5.1f}%)")
    
    print(f"\n📄 LARGEST FILES (by code lines)")
    for i, file_info in enumerate(metrics['largest_files'][:10], 1):
        print(f"   {i:2}. {file_info['path']:50} {file_info['code_lines']:6,} lines")
    
    print("\n" + "="*60)


def main():
    if len(sys.argv) < 2:
        print("Usage: python analyze_project.py <project_path>")
        print("Example: python analyze_project.py /path/to/your/project")
        sys.exit(1)
    
    project_path = sys.argv[1]
    print(f"Analyzing project: {project_path}")
    
    metrics = analyze_project(project_path)
    print_metrics(metrics)
    
    # Optionally save to JSON
    if len(sys.argv) > 2 and sys.argv[2] == '--json':
        output_file = 'project_metrics.json'
        # Convert defaultdict to dict for JSON serialization
        metrics_dict = {
            'total_files': metrics['total_files'],
            'total_lines': metrics['total_lines'],
            'total_code_lines': metrics['total_code_lines'],
            'languages': dict(metrics['languages']),
            'directories': dict(metrics['directories']),
            'largest_files': metrics['largest_files']
        }
        with open(output_file, 'w') as f:
            json.dump(metrics_dict, f, indent=2)
        print(f"\n✅ Metrics saved to {output_file}")


if __name__ == '__main__':
    main()
