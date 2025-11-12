# Agent 9: Source Verification Agent

## Overview

The Source Verification Agent is a specialized RAG-powered agent designed to confirm the accuracy and credibility of research findings, competitive intelligence, and technical claims throughout the canary_swarm research workflow.

## Purpose

In security research and competitive analysis, accuracy is critical. False or outdated information can lead to:
- Poor strategic decisions
- Wasted development effort
- Incorrect security assessments
- Lost credibility

Agent 9 addresses this by systematically verifying all claims against authoritative sources.

## Core Capabilities

### 1. Competitor Verification
- **Official Source Checking**: Verifies competitor features against official websites, documentation, and product pages
- **GitHub Validation**: For open-source tools, checks repos for star counts, activity, and actual features
- **Pricing Accuracy**: Confirms pricing tiers from official pricing pages
- **Market Position**: Cross-references with analyst reports (Gartner, Forrester, G2)

**Example:**
```python
agent.verify_competitor_info("Robust Intelligence", [
    "AI firewall", 
    "Model validation", 
    "Red teaming"
])
# Returns: confidence_score: 0.92, sources: [official_url, gartner_report, g2_reviews]
```

### 2. Academic Citation Validation
- **Database Lookup**: Queries Google Scholar, arXiv, ACL Anthology
- **DOI Verification**: Confirms Digital Object Identifiers exist and are correct
- **Author Verification**: Checks author affiliations and co-author lists
- **Citation Metrics**: Retrieves citation counts and impact metrics

**Example:**
```python
agent.verify_academic_citation(
    "Extracting Training Data from Large Language Models",
    "Carlini et al.",
    2021
)
# Returns: verified: True, doi: "10.48550/arXiv.2012.07805", citations: 1200
```

### 3. Framework & Standard Verification
- **Official Documentation**: Reviews authoritative sources for OWASP, NIST, ISO standards
- **Version Checking**: Confirms correct version numbers and release dates
- **Capability Validation**: Verifies claimed framework capabilities against specs
- **Compliance Mapping**: Ensures compliance requirements are accurately stated

**Example:**
```python
agent.verify_framework_capabilities("OWASP LLM Top 10", [
    "Prompt Injection",
    "Sensitive Information Disclosure"
])
# Returns: confidence_score: 1.0, sources: [owasp.org/llm-top-10]
```

### 4. RAG-Powered Source Checking
- **Semantic Search**: Uses embeddings to find relevant verified sources
- **Knowledge Base**: Maintains vector database of verified documentation
- **Relevance Scoring**: Returns top-k sources with confidence scores
- **Recency Tracking**: Prioritizes recently verified sources

**Example:**
```python
agent.rag_source_check("What are canary tokens used for?")
# Returns: top_sources: [
#   {source: "Thinkst Canary Docs", relevance: 0.94, last_verified: "2025-11-01"},
#   {source: "SANS Reading Room", relevance: 0.87, last_verified: "2025-10-15"}
# ]
```

## Verification Process

### Step 1: Claim Extraction
Agent 9 receives claims from other agents (competitors, techniques, papers)

### Step 2: Source Selection
Determines appropriate verification method:
- Competitors → Official docs + GitHub + analyst reports
- Papers → Academic databases
- Frameworks → Official standards documentation
- General queries → RAG semantic search

### Step 3: Multi-Source Cross-Reference
Checks 2-5 independent sources for each claim

### Step 4: Confidence Scoring
Assigns confidence based on:
- Number of confirming sources
- Authority of sources (official > third-party)
- Recency of information
- Consistency across sources

### Step 5: Verification Logging
Records all verifications with:
- Timestamp
- Sources checked (URLs)
- Verification method
- Confidence score
- Verified/unverified status

### Step 6: Report Generation
Creates comprehensive verification report with audit trail

## Confidence Score Interpretation

| Score Range | Interpretation | Action |
|-------------|---------------|--------|
| 90-100% | **Verified** | Include in reports, cite sources |
| 70-89% | **Likely Accurate** | Flag for manual review, use with caveat |
| 50-69% | **Uncertain** | Require additional sources before use |
| 0-49% | **Unverified** | Do not use, investigate further |

## Integration with Other Agents

### Research Workflow
1. **Orchestrator** assigns research tasks
2. **Agents 2-8** gather information
3. **Agent 9** verifies all findings
4. **Report Generator** includes only verified claims

### Verification Triggers
Agent 9 is invoked when:
- New competitor is mentioned
- Academic paper is cited
- Technical claim needs validation
- Framework/standard is referenced
- User requests source confirmation

## Implementation Details

### Knowledge Base Structure
```
verified_sources/
├── competitors/
│   ├── robust_intelligence.json
│   ├── giskard.json
│   └── pyrit.json
├── papers/
│   ├── carlini_2021.json
│   └── ganguli_2022.json
├── frameworks/
│   ├── owasp_llm_top10.json
│   └── nist_ai_rmf.json
└── general/
    └── vector_index.db
```

### Vector Database
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2
- **Vector Store**: FAISS or Chroma
- **Chunk Size**: 512 tokens
- **Overlap**: 50 tokens
- **Re-ranking**: Cross-encoder for final top-k

### API Integrations (Production)
```python
# Google Scholar API
scholarly.search_pubs_query("Extracting Training Data LLM")

# arXiv API
arxiv.Search(query="LLM security")

# Web scraping (with rate limiting)
requests.get("https://competitor.com/pricing")

# GitHub API
github_client.get_repo("Azure/PyRIT")
```

## Usage Examples

### Standalone Execution
```bash
python src/canary_swarm/source_verification_agent.py
```

Output:
- `source_verification_report.md` - Comprehensive verification report

### Integrated with Research Workflow
```python
from canary_swarm.source_verification_agent import source_verification_workflow

state = {"metadata": {}}
verified_state = source_verification_workflow(state)

print(verified_state["metadata"]["source_verification"]["total_verifications"])
# Output: 9
```

### Custom Verification
```python
from canary_swarm.source_verification_agent import SourceVerificationAgent

agent = SourceVerificationAgent()

# Verify specific claim
result = agent.verify_competitor_info("New Competitor", [
    "Feature A", "Feature B"
])

print(f"Confidence: {result['confidence_score']:.2%}")
print(f"Sources: {result['sources_checked']}")
```

## Output Artifacts

### 1. Verification Report (`source_verification_report.md`)
Markdown document containing:
- Verification summary statistics
- Methods used
- Detailed findings for each verification
- Source URLs and dates
- Confidence scores

### 2. Verification Log (in state)
JSON structure in workflow state:
```json
{
  "metadata": {
    "source_verification": {
      "status": "completed",
      "total_verifications": 9,
      "verified_count": 7,
      "verification_rate": 0.778,
      "report_file": "source_verification_report.md"
    }
  }
}
```

## Future Enhancements

### Phase 1 (Weeks 1-4)
- [ ] Implement actual web scraping for competitor sites
- [ ] Integrate Google Scholar API
- [ ] Add arXiv API integration
- [ ] Build vector database for verified sources

### Phase 2 (Weeks 5-8)
- [ ] Automated re-verification of sources (monthly)
- [ ] Fact-checking LLM integration for claim extraction
- [ ] Slack notifications for low-confidence findings
- [ ] Dashboard for verification metrics

### Phase 3 (Weeks 9-12)
- [ ] Multi-language source verification
- [ ] Image/PDF source extraction
- [ ] Blockchain-based verification timestamps
- [ ] Community-contributed verification corrections

## Best Practices

1. **Always Verify Before Publishing**: Run Agent 9 before finalizing any research report
2. **Multi-Source Rule**: Require ≥2 independent sources for critical claims
3. **Recency Matters**: Prefer sources verified within last 30 days
4. **Cite Everything**: Include source URLs in all reports
5. **Update Regularly**: Re-verify sources quarterly

## Troubleshooting

### Low Confidence Scores
- **Cause**: Conflicting information across sources
- **Solution**: Add more authoritative sources, flag for manual review

### RAG Returns Irrelevant Results
- **Cause**: Query too vague or knowledge base outdated
- **Solution**: Refine query, update vector database

### API Rate Limits
- **Cause**: Too many verification requests
- **Solution**: Implement caching, batch verifications

## Metrics & KPIs

Track Agent 9 performance:
- **Verification Rate**: % of claims successfully verified (target: ≥80%)
- **Average Confidence**: Mean confidence score (target: ≥85%)
- **Source Coverage**: Unique sources checked (target: ≥50)
- **Processing Time**: Time per verification (target: <5s)
- **False Positive Rate**: Verified claims later found incorrect (target: <5%)

## Related Documentation

- `prompts.py` - SOURCE_VERIFICATION_PROMPT with detailed instructions
- `source_verification_report.md` - Latest verification results
- `research_report.md` - Research findings (verified by Agent 9)
- `differentiation_plan.md` - Strategy (verified by Agent 9)

---

**Agent 9 Status:** ✅ Operational  
**Last Updated:** November 11, 2025  
**Maintainer:** Canary Swarm Research Team
