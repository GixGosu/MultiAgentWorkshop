"""
Notebook Source Citation Agent
Uses Agent 9 to review the research notebook and add citations to all data claims.
"""
import sys
from pathlib import Path
import json
import re

sys.path.insert(0, str(Path(__file__).parent.parent))

from canary_swarm.source_verification_agent import SourceVerificationAgent


class NotebookCitationAgent:
    """
    Reviews Jupyter notebook and adds source citations to data claims.
    """
    
    def __init__(self, notebook_path: str):
        self.notebook_path = notebook_path
        self.verification_agent = SourceVerificationAgent()
        self.citations_added = 0
        
    def load_notebook(self):
        """Load the Jupyter notebook."""
        with open(self.notebook_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def save_notebook(self, notebook):
        """Save the updated notebook."""
        with open(self.notebook_path, 'w', encoding='utf-8') as f:
            json.dump(notebook, f, indent=2, ensure_ascii=False)
    
    def identify_claims(self, cell_content: str) -> list:
        """
        Identify data claims that need citation.
        
        Claims include:
        - Competitor mentions with features/pricing
        - Academic paper references
        - Framework/standard mentions
        - Specific statistics or numbers
        """
        claims = []
        
        # Competitor mentions
        competitors = [
            "Robust Intelligence", "Giskard", "CalypsoAI", "HiddenLayer",
            "PyRIT", "Garak", "PromptFoo", "OWASP", "Canarytokens"
        ]
        
        for comp in competitors:
            if comp in cell_content:
                claims.append({
                    "type": "competitor",
                    "subject": comp,
                    "context": self._extract_context(cell_content, comp)
                })
        
        # Academic papers
        paper_patterns = [
            r'"([^"]+)".*?\(([^)]+)\)',  # "Title" (Authors, Year)
            r'([A-Z][^.!?]*?et al\.[^.!?]*?20\d{2})',  # Author et al. Year
        ]
        
        for pattern in paper_patterns:
            matches = re.findall(pattern, cell_content)
            for match in matches:
                if isinstance(match, tuple):
                    title = match[0] if len(match) > 0 else ""
                    if len(title) > 10:  # Likely a paper title
                        claims.append({
                            "type": "paper",
                            "subject": title,
                            "context": str(match)
                        })
        
        # Framework mentions
        frameworks = ["OWASP LLM Top 10", "NIST AI RMF", "ISO 27001", "SOC2", "GDPR", "HIPAA"]
        for framework in frameworks:
            if framework in cell_content:
                claims.append({
                    "type": "framework",
                    "subject": framework,
                    "context": self._extract_context(cell_content, framework)
                })
        
        # Pricing mentions
        if re.search(r'\$\d+[KM]?', cell_content):
            pricing_matches = re.findall(r'(\w+[^.]*?\$\d+[KM]?[^.]*?)', cell_content)
            for match in pricing_matches:
                claims.append({
                    "type": "pricing",
                    "subject": "pricing claim",
                    "context": match
                })
        
        return claims
    
    def _extract_context(self, content: str, keyword: str, window: int = 100) -> str:
        """Extract context around a keyword."""
        idx = content.find(keyword)
        if idx == -1:
            return ""
        start = max(0, idx - window)
        end = min(len(content), idx + len(keyword) + window)
        return content[start:end]
    
    def add_citations_to_cell(self, cell_content: str, claims: list) -> str:
        """
        Add citations to cell content based on verified claims.
        """
        if not claims:
            return cell_content
        
        updated_content = cell_content
        citation_section = "\n\n---\n\n**Sources:**\n\n"
        citations = []
        
        for claim in claims:
            if claim["type"] == "competitor":
                verification = self.verification_agent.verify_competitor_info(
                    claim["subject"], []
                )
                if verification.get("confidence_score", 0) > 0.7:
                    sources = verification.get("sources_checked", [])
                    if sources:
                        citations.append(f"- **{claim['subject']}**: {', '.join(sources)}")
                        self.citations_added += 1
            
            elif claim["type"] == "framework":
                verification = self.verification_agent.verify_framework_capabilities(
                    claim["subject"], []
                )
                if verification.get("confidence_score", 0) > 0.7:
                    sources = verification.get("sources_checked", [])
                    if sources:
                        citations.append(f"- **{claim['subject']}**: {', '.join(sources)}")
                        self.citations_added += 1
            
            elif claim["type"] == "paper":
                # Extract potential authors and year
                title = claim["subject"]
                verification = self.verification_agent.verify_academic_citation(
                    title, "Various authors", 2023
                )
                if verification.get("verified", False):
                    doi = verification.get("doi")
                    if doi:
                        citations.append(f"- **{title[:50]}...**: DOI: {doi}")
                        self.citations_added += 1
        
        if citations:
            citation_section += "\n".join(citations)
            
            # Check if sources section already exists
            if "**Sources:**" not in updated_content:
                updated_content += citation_section
        
        return updated_content
    
    def process_notebook(self):
        """
        Main workflow: Load notebook, identify claims, add citations, save.
        """
        print("="*60)
        print("🔍 Agent 9: Notebook Source Citation Workflow")
        print("="*60)
        print(f"📓 Processing: {self.notebook_path}\n")
        
        notebook = self.load_notebook()
        cells = notebook.get("cells", [])
        
        print(f"📊 Total cells: {len(cells)}")
        print("🔎 Scanning for data claims...\n")
        
        markdown_cells = [c for c in cells if c.get("cell_type") == "markdown"]
        print(f"📝 Markdown cells to review: {len(markdown_cells)}\n")
        
        for i, cell in enumerate(cells):
            if cell.get("cell_type") != "markdown":
                continue
            
            # Get cell content
            source = cell.get("source", [])
            if isinstance(source, list):
                content = "".join(source)
            else:
                content = source
            
            # Skip if already has citations
            if "**Sources:**" in content:
                print(f"  Cell {i+1}: ⏭️  Already cited, skipping")
                continue
            
            # Identify claims
            claims = self.identify_claims(content)
            
            if claims:
                print(f"  Cell {i+1}: 🔍 Found {len(claims)} claims - adding citations...")
                
                # Add citations
                updated_content = self.add_citations_to_cell(content, claims)
                
                # Update cell
                cells[i]["source"] = updated_content.split("\n")
            else:
                print(f"  Cell {i+1}: ✓ No claims requiring citation")
        
        # Save updated notebook
        notebook["cells"] = cells
        self.save_notebook(notebook)
        
        print("\n" + "="*60)
        print("✅ Citation Process Complete!")
        print("="*60)
        print(f"📊 Citations added: {self.citations_added}")
        print(f"📓 Updated notebook: {self.notebook_path}")
        print("="*60)


def main():
    """Execute notebook citation workflow."""
    notebook_path = "canary_swarm_research.ipynb"
    
    agent = NotebookCitationAgent(notebook_path)
    agent.process_notebook()
    
    print("\n✨ Review the updated notebook to see source citations!")


if __name__ == "__main__":
    main()
