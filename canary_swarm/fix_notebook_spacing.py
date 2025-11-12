"""
Fix notebook spacing by properly formatting all markdown cells.
"""
import json
import re


def fix_markdown_spacing(text):
    """
    Fix spacing issues in markdown text.
    Adds proper newlines between sections.
    """
    # Add newlines after anchor tags
    text = re.sub(r'(<a id="[^"]+"></a>)', r'\1\n\n', text)
    
    # Add newlines before headers
    text = re.sub(r'([^\n])(#{1,6} )', r'\1\n\n\2', text)
    
    # Add newlines after headers (if not already present)
    text = re.sub(r'(#{1,6} [^\n]+)([^\n])', r'\1\n\n\2', text)
    
    # Fix multiple newlines (max 2)
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    # Add newlines before bullet points if not present
    text = re.sub(r'([^\n])(\n- )', r'\1\n\2', text)
    
    # Add newlines before numbered lists
    text = re.sub(r'([^\n])(\n\d+\. )', r'\1\n\2', text)
    
    # Add space after list items before next paragraph
    text = re.sub(r'(  - [^\n]+)([A-Z])', r'\1\n\n\2', text)
    
    # Fix "---" separators
    text = re.sub(r'([^\n])(---)', r'\1\n\n\2', text)
    text = re.sub(r'(----)([^\n])', r'\1\n\n\2', text)
    
    # Fix **bold** followed by text on same line
    text = re.sub(r'(\*\*[^\*]+\*\*)([A-Z])', r'\1\n\2', text)
    
    return text


def fix_notebook_spacing(notebook_path):
    """Load, fix, and save the notebook."""
    print(f"Loading notebook: {notebook_path}")
    
    with open(notebook_path, 'r', encoding='utf-8') as f:
        notebook = json.load(f)
    
    cells = notebook.get('cells', [])
    fixed_count = 0
    
    for i, cell in enumerate(cells):
        if cell.get('cell_type') != 'markdown':
            continue
        
        # Get source
        source = cell.get('source', [])
        if isinstance(source, list):
            text = ''.join(source)
        else:
            text = source
        
        # Fix spacing
        fixed_text = fix_markdown_spacing(text)
        
        if fixed_text != text:
            # Convert to list with proper newlines
            lines = fixed_text.split('\n')
            # Add newline char back to each line except last
            source_list = [line + '\n' if i < len(lines) - 1 else line 
                          for i, line in enumerate(lines)]
            
            cell['source'] = source_list
            fixed_count += 1
            print(f"  Fixed cell {i+1}")
    
    # Save fixed notebook
    with open(notebook_path, 'w', encoding='utf-8') as f:
        json.dump(notebook, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Fixed {fixed_count} cells")
    print(f"✅ Saved: {notebook_path}")


if __name__ == "__main__":
    fix_notebook_spacing("canary_swarm_research.ipynb")
    print("\n✨ Notebook spacing fixed!")
