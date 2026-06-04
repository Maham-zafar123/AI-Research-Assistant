from dotenv import load_dotenv
load_dotenv()

import os
from typing import TypedDict, Annotated
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langgraph.graph import StateGraph, END
import operator

# ─────────────────────────────────────────────
# LLM Setup
# ─────────────────────────────────────────────

groq_llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.3,
    max_tokens=4096,
)

# ─────────────────────────────────────────────
# State Definition
# ─────────────────────────────────────────────

class ResearchState(TypedDict):
    paper_text: str
    summary: str
    key_findings: str
    methodology: str
    contributions: str
    simplified: str
    final_output: str
    error: str

# ─────────────────────────────────────────────
# Agent Nodes
# ─────────────────────────────────────────────

def summarize_node(state: ResearchState) -> ResearchState:
    """Generate a concise abstract-style summary."""
    try:
        paper_text = state["paper_text"][:12000]  # Limit tokens
        messages = [
            SystemMessage(content="""You are an expert academic summarizer. 
            Generate a concise, clear summary of the research paper in 3-5 sentences.
            Focus on: what the paper is about, what problem it solves, and the main result.
            Be precise and academic in tone."""),
            HumanMessage(content=f"Summarize this research paper:\n\n{paper_text}")
        ]
        response = groq_llm.invoke(messages)
        return {**state, "summary": response.content}
    except Exception as e:
        return {**state, "error": str(e)}


def key_findings_node(state: ResearchState) -> ResearchState:
    """Extract key findings and results."""
    try:
        paper_text = state["paper_text"][:12000]
        messages = [
            SystemMessage(content="""You are a research analyst. 
            Extract the key findings, results, and conclusions from this paper.
            Format as a numbered list (1., 2., 3., ...).
            Include only factual findings mentioned in the paper."""),
            HumanMessage(content=f"Extract key findings from:\n\n{paper_text}")
        ]
        response = groq_llm.invoke(messages)
        return {**state, "key_findings": response.content}
    except Exception as e:
        return {**state, "error": str(e)}


def methodology_node(state: ResearchState) -> ResearchState:
    """Extract methodology and approach."""
    try:
        paper_text = state["paper_text"][:12000]
        messages = [
            SystemMessage(content="""You are a technical reviewer.
            Describe the methodology, approach, tools, datasets, and techniques used in this paper.
            Format clearly with bullet points.
            If methodology is not clearly described, say so."""),
            HumanMessage(content=f"Extract methodology from:\n\n{paper_text}")
        ]
        response = groq_llm.invoke(messages)
        return {**state, "methodology": response.content}
    except Exception as e:
        return {**state, "error": str(e)}


def contributions_node(state: ResearchState) -> ResearchState:
    """Extract main contributions."""
    try:
        paper_text = state["paper_text"][:12000]
        messages = [
            SystemMessage(content="""You are a research evaluator.
            List the main contributions of this paper to its field.
            What is novel or innovative about this work?
            Format as a numbered list."""),
            HumanMessage(content=f"Extract contributions from:\n\n{paper_text}")
        ]
        response = groq_llm.invoke(messages)
        return {**state, "contributions": response.content}
    except Exception as e:
        return {**state, "error": str(e)}


def simplify_node(state: ResearchState) -> ResearchState:
    """Generate a simplified, layman-friendly explanation."""
    try:
        summary = state.get("summary", "")
        findings = state.get("key_findings", "")
        messages = [
            SystemMessage(content="""You are a science communicator who explains complex research to general audiences.
            Using simple language (avoid jargon), explain:
            - What this research is about (1-2 sentences)
            - Why it matters (1-2 sentences)  
            - What was discovered or built (2-3 sentences)
            Write as if explaining to a curious high school student."""),
            HumanMessage(content=f"Simplify this research:\n\nSummary: {summary}\n\nFindings: {findings}")
        ]
        response = groq_llm.invoke(messages)
        return {**state, "simplified": response.content}
    except Exception as e:
        return {**state, "error": str(e)}


def compile_output_node(state: ResearchState) -> ResearchState:
    """Compile all results into final structured output."""
    try:
        final = f"""# 📄 Research Paper Analysis

## 📝 Summary
{state.get('summary', 'Not available')}

## 🔍 Key Findings
{state.get('key_findings', 'Not available')}

## ⚙️ Methodology
{state.get('methodology', 'Not available')}

## 🌟 Main Contributions
{state.get('contributions', 'Not available')}

## 💡 Simplified Explanation (For Everyone)
{state.get('simplified', 'Not available')}
"""
        return {**state, "final_output": final}
    except Exception as e:
        return {**state, "error": str(e)}


# ─────────────────────────────────────────────
# Build the Graph
# ─────────────────────────────────────────────

def build_graph():
    workflow = StateGraph(ResearchState)

    # Add nodes
    workflow.add_node("summarize", summarize_node)
    workflow.add_node("key_findings", key_findings_node)
    workflow.add_node("methodology", methodology_node)
    workflow.add_node("contributions", contributions_node)
    workflow.add_node("simplify", simplify_node)
    workflow.add_node("compile", compile_output_node)

    # Set entry point
    workflow.set_entry_point("summarize")

    # Define sequential flow
    workflow.add_edge("summarize", "key_findings")
    workflow.add_edge("key_findings", "methodology")
    workflow.add_edge("methodology", "contributions")
    workflow.add_edge("contributions", "simplify")
    workflow.add_edge("simplify", "compile")
    workflow.add_edge("compile", END)

    return workflow.compile()


# Compile graph
graph = build_graph()


# ─────────────────────────────────────────────
# Main runner for direct testing
# ─────────────────────────────────────────────

if __name__ == "__main__":
    test_text = """
    This paper presents a novel deep learning approach for image classification
    using convolutional neural networks. We achieve 98% accuracy on CIFAR-10
    dataset using our proposed architecture with residual connections.
    The model was trained on 50,000 images and tested on 10,000 images.
    Our main contribution is a lightweight architecture suitable for mobile devices.
    """
    result = graph.invoke({
        "paper_text": test_text,
        "summary": "",
        "key_findings": "",
        "methodology": "",
        "contributions": "",
        "simplified": "",
        "final_output": "",
        "error": "",
    })
    print(result["final_output"])
