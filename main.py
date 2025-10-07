#!/usr/bin/env python3
"""
Comprehensive Contract Analysis Pipeline
========================================

This script provides a complete contract analysis system that:
1. Loads and processes PDF contracts
2. Extracts key entities (parties, dates, financial details, obligations)
3. Analyzes and classifies contract clauses
4. Assigns risk scores to clauses and overall contract
5. Generates comprehensive contract summaries

Usage:
    python main.py
"""

import os
import sys
import json
from typing import Dict, List, Any
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Import all analysis modules
from modules.load import load_and_process_pdf
from modules.extraction import extract_entities, print_extracted_entities
from modules.Clauseanalysis import analyze_and_classify_clauses
from modules.riskscore import assign_risk_scores_to_contract
from modules.summarization import generate_contract_summary

def print_section_header(title: str):
    """Print a formatted section header."""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

def print_clause_analysis(analysis: Dict[str, Any]):
    """Print clause analysis results."""
    if "error" in analysis:
        print(f"❌ Error in clause analysis: {analysis['error']}")
        return
    
    clauses = analysis.get("clauses", [])
    print(f"\n📋 CLAUSE ANALYSIS RESULTS ({len(clauses)} clauses analyzed)")
    print("-" * 50)
    
    for i, clause in enumerate(clauses, 1):
        print(f"\n{i}. Classification: {clause.get('classification', 'Unknown')}")
        print(f"   Risk Flag: {'🔴 HIGH RISK' if clause.get('risk_flag') else '🟢 LOW RISK'}")
        print(f"   Explanation: {clause.get('explanation', 'No explanation provided')}")
        print(f"   Text: {clause.get('clause_text', 'No text')[:100]}...")

def print_risk_assessment(risk_data: Dict[str, Any]):
    """Print risk assessment results."""
    if "error" in risk_data:
        print(f"❌ Error in risk assessment: {risk_data['error']}")
        return
    
    overall_score = risk_data.get("overall_risk_score", 0)
    clauses = risk_data.get("clauses", [])
    
    print(f"\n⚠️  RISK ASSESSMENT RESULTS")
    print("-" * 50)
    print(f"Overall Contract Risk Score: {overall_score}/10")
    
    # Risk level interpretation
    if overall_score <= 3:
        risk_level = "🟢 LOW RISK"
    elif overall_score <= 6:
        risk_level = "🟡 MODERATE RISK"
    else:
        risk_level = "🔴 HIGH RISK"
    
    print(f"Risk Level: {risk_level}")
    
    print(f"\nDetailed Risk Analysis ({len(clauses)} clauses):")
    for i, clause in enumerate(clauses, 1):
        risk_score = clause.get('risk_score', 0)
        classification = clause.get('classification', 'Unknown')
        print(f"\n{i}. Risk Score: {risk_score}/10 ({classification})")
        print(f"   Explanation: {clause.get('explanation', 'No explanation')}")
        print(f"   Text: {clause.get('clause_text', 'No text')[:80]}...")

def print_contract_summary(summary: str):
    """Print contract summary."""
    print(f"\n📄 CONTRACT SUMMARY")
    print("-" * 50)
    print(summary)

def save_results_to_file(results: Dict[str, Any], filename: str = "contract_analysis_results.json"):
    """Save analysis results to a JSON file."""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False, default=str)
        print(f"\n💾 Results saved to: {filename}")
    except Exception as e:
        print(f"❌ Error saving results: {e}")

def main():
    """Main function to run the complete contract analysis pipeline."""
    print_section_header("CONTRACT ANALYSIS PIPELINE")
    
    # Get file path from environment variable or use default
    file_path = os.getenv("CONTRACT_FILE_PATH", "data/SampleContract.pdf")
    
    print(f"📁 Processing contract: {file_path}")
    print(f"🕒 Starting analysis at: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Initialize results dictionary
    analysis_results = {
        "file_path": file_path,
        "timestamp": __import__('datetime').datetime.now().isoformat(),
        "steps_completed": [],
        "errors": []
    }
    
    try:
        # Step 1: Load and process PDF
        print_section_header("STEP 1: LOADING AND PROCESSING PDF")
        chunks = load_and_process_pdf(file_path)
        
        if not chunks:
            print("❌ Failed to load PDF. Exiting.")
            analysis_results["errors"].append("Failed to load PDF")
            return analysis_results
        
        analysis_results["steps_completed"].append("PDF Loading")
        analysis_results["total_chunks"] = len(chunks)
        print(f"✅ Successfully loaded {len(chunks)} chunks from PDF")
        
        # Step 2: Extract entities
        print_section_header("STEP 2: EXTRACTING ENTITIES")
        entities = extract_entities(chunks)
        
        if not entities:
            print("❌ Failed to extract entities")
            analysis_results["errors"].append("Failed to extract entities")
            return analysis_results
        
        analysis_results["steps_completed"].append("Entity Extraction")
        analysis_results["entities"] = entities
        print_extracted_entities(entities)
        
        # Step 3: Analyze clauses
        print_section_header("STEP 3: ANALYZING CONTRACT CLAUSES")
        clause_analysis = analyze_and_classify_clauses(chunks)
        
        analysis_results["steps_completed"].append("Clause Analysis")
        analysis_results["clause_analysis"] = clause_analysis
        print_clause_analysis(clause_analysis)
        
        # Step 4: Risk assessment
        print_section_header("STEP 4: RISK ASSESSMENT")
        risk_assessment = assign_risk_scores_to_contract(chunks)
        
        analysis_results["steps_completed"].append("Risk Assessment")
        analysis_results["risk_assessment"] = risk_assessment
        print_risk_assessment(risk_assessment)
        
        # Step 5: Generate summary
        print_section_header("STEP 5: GENERATING CONTRACT SUMMARY")
        # Combine all chunks for summary
        full_text = "\n".join(chunks)
        summary = generate_contract_summary(full_text)
        
        analysis_results["steps_completed"].append("Summary Generation")
        analysis_results["summary"] = summary
        print_contract_summary(summary)
        
        # Step 6: Save results
        print_section_header("STEP 6: SAVING RESULTS")
        save_results_to_file(analysis_results)
        
        # Final summary
        print_section_header("ANALYSIS COMPLETE")
        print(f"✅ Successfully completed all {len(analysis_results['steps_completed'])} analysis steps")
        print(f"📊 Total chunks processed: {analysis_results.get('total_chunks', 0)}")
        print(f"📋 Entities extracted: {len(entities.get('parties', []))} parties, {len(entities.get('dates', []))} dates")
        print(f"⚠️  Overall risk score: {risk_assessment.get('overall_risk_score', 'N/A')}/10")
        
        if analysis_results["errors"]:
            print(f"⚠️  {len(analysis_results['errors'])} errors encountered during analysis")
        
        return analysis_results
        
    except Exception as e:
        print(f"❌ Critical error in main pipeline: {e}")
        analysis_results["errors"].append(f"Critical error: {str(e)}")
        return analysis_results

if __name__ == "__main__":
    results = main()
    
    # Exit with appropriate code
    if results.get("errors"):
        sys.exit(1)
    else:
        sys.exit(0)
